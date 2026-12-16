"""설계 근거 확인: 표별 행 수, 가장 중요한 제약(외래 키)을 끄면 생기는 일, 제약 위반 4가지. 실행: python scripts/design_evidence.py"""
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TABLES = ("member", "seat", "reservation", "payment", "event", "mission", "team", "participation", "coupon")


def build():
    con = sqlite3.connect(":memory:", isolation_level=None)
    for name in ("schema.sql", "sample_data.sql"):
        con.executescript((ROOT / name).read_text(encoding="utf-8"))
    return con


def one(con, sql):
    return con.execute(sql).fetchone()[0]


print("== 1. 표별 행 수")
con = build()
for name in TABLES:
    print(f"{name}: {one(con, f'SELECT COUNT(*) FROM {name}')}행")

ORPHAN = ("INSERT INTO reservation (reservation_id, member_id, seat_id, start_at, hours, status) "
          "VALUES (99, 999, 1, '2026-12-20 10:00', 1, '예약확정')")
ALL = "SELECT COUNT(*) FROM reservation WHERE status = '예약확정'"
BOARD = ("SELECT COUNT(*) FROM reservation AS r INNER JOIN member AS m ON m.member_id = r.member_id "
         "WHERE r.status = '예약확정'")

print("\n== 2. 외래 키 검사를 켠 것과 끈 것")
for switch in ("ON", "OFF"):
    con = build()
    con.execute(f"PRAGMA foreign_keys = {switch}")
    try:
        con.execute(ORPHAN)
        result = "저장됨"
    except sqlite3.IntegrityError as error:
        result = f"거부: {error}"
    print(f"[{switch}] 없는 회원 999의 예약 → {result}")
    print(f"      확정 예약 수 {one(con, ALL)} / 이름이 붙은 좌석 배정표 {one(con, BOARD)}행")

print("\n== 3. 제약 위반 4가지")
con = build()
con.execute("PRAGMA foreign_keys = ON")
INSERT = "INSERT INTO member (member_id, name, phone, joined_on) VALUES "
attempts = [
    ("기본 키", INSERT + "(1, '회원새로', '010-0000-0100', '2026-12-10')"),
    ("외래 키", ORPHAN),
    ("NOT NULL", INSERT + "(13, NULL, '010-0000-0013', '2026-12-10')"),
    ("UNIQUE", INSERT + "(14, '회원새로', '010-0000-0001', '2026-12-10')"),
]
for label, sql in attempts:
    try:
        con.execute(sql)
        print(f"{label}: 거부되지 않음")
    except sqlite3.IntegrityError as error:
        print(f"{label}: IntegrityError: {error}")
