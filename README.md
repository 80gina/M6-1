# 영드림스터디카페 데이터베이스

좌석 예약·결제와 퀴즈 이벤트 기록을 관리하는 관계형 데이터베이스입니다. 샘플 데이터는 전부 지어낸 값입니다.

![ERD](erd.png)

## 🩺 사전평가 지적별 답

평가 항목 17개의 부족한 점·보완을 번호별로 답했습니다: [docs/평가보완.md](docs/평가보완.md)

## 📚 미션 답안

모든 답은 [docs/미션답안.md](docs/미션답안.md)에 모았습니다.

| 질문 | 링크 |
| --- | --- |
| 🗺️ ERD, 기본 키와 관계 | [답 보기](docs/미션답안.md#g1-erd와-키와-관계) |
| ✅ 한 표의 중복·갱신 이상 | [답 보기](docs/미션답안.md#g2-한-표에-모으면-생기는-문제) |
| 🚫 제약 4가지의 거부 결과 | [답 보기](docs/미션답안.md#g3-제약-네-가지) |
| ⭐ 가장 중요한 제약 | [답 보기](docs/미션답안.md#g4-가장-중요한-제약) |
| ❓ 업무 질문이 설계에 준 영향 | [답 보기](docs/미션답안.md#g5-업무-질문과-설계) |
| 🔗 1:N 관계와 샘플 데이터 | [답 보기](docs/미션답안.md#g6-1n-관계와-샘플-데이터) |
| ▶️ 조회·조인·집계·서브쿼리·수정·삭제 | [답 보기](docs/미션답안.md#g7-쿼리와-업무-질문) |
| 🎁 보너스 | [답 보기](docs/미션답안.md#b-보너스) |
| 🩺 사전평가 보완 | [답 보기](docs/미션답안.md#e-사전평가-보완) |

## 사용한 데이터베이스

SQLite 3.50.4 (Python 3.14.7에 내장). 선택 이유는 [observations.md](observations.md) 4번에 있습니다.

## 실행 순서

`schema.sql` → `sample_data.sql` → `queries.sql`

한 번에 실행하려면 이 폴더에서 다음 명령을 입력합니다. 기존 `studycafe.db`를 지우고 새로 만듭니다.

```
python run.py
```

중복·불일치 실험과 제약 위반 4가지는 다음 명령으로 다시 볼 수 있습니다.

```
python run.py observe
```

## 파일

| 파일 | 내용 |
| --- | --- |
| `erd.png` | 테이블과 관계 그림 |
| `schema.sql` | 테이블 만들기 |
| `sample_data.sql` | 샘플 데이터: 9개 표 모두 10행 이상 (12·10·20·12·10·12·10·16·10행) |
| `queries.sql` | 업무 질문, SQL 10개, 실행 결과 |
| `observations.md` | 불일치 관찰, 제약 위반 기록, DB 선택 이유 |
| `scripts/design_evidence.py` | 행 수, 외래 키 켬/끔 비교, 제약 위반 4가지 |
| `run.py` | SQL 파일을 순서대로 실행하는 도우미 (표준 라이브러리만 사용) |

## 테이블

| 테이블 | 한 행의 뜻 | 연결 |
| --- | --- | --- |
| `member` | 회원 한 명 | |
| `seat` | 좌석 하나 (스터디룸·독서실) | |
| `reservation` | 예약 한 건 | member 1:N, seat 1:N |
| `payment` | 결제 한 건 | reservation 1:0~1, coupon 1:0~1 |
| `event` | 이벤트 하나 | |
| `mission` | 이벤트 안의 퀴즈 미션 | event 1:N |
| `team` | 이벤트에 참여한 팀 | event 1:N |
| `participation` | 회원이 미션을 한 번 푼 기록 | member·team·mission 1:N |
| `coupon` | 발급한 쿠폰 한 장 | member 1:N, event 1:N |

## ERD (글자 그림)

```mermaid
erDiagram
    member ||--o{ reservation : "1:N"
    seat ||--o{ reservation : "1:N"
    reservation ||--o| payment : "1:0~1"
    coupon |o--o| payment : "0~1"
    member ||--o{ coupon : "1:N"
    event ||--o{ coupon : "1:N"
    event ||--o{ mission : "1:N"
    event ||--o{ team : "1:N"
    member ||--o{ participation : "1:N"
    team ||--o{ participation : "1:N"
    mission ||--o{ participation : "1:N"
    member {
        int member_id PK
        text name "NOT NULL"
        text phone UK "NOT NULL"
    }
    seat {
        int seat_id PK
        text seat_code UK
    }
    reservation {
        int reservation_id PK
        int member_id FK
        int seat_id FK
        text status
    }
    payment {
        int payment_id PK
        int reservation_id FK, UK
        int coupon_id FK, UK
    }
    event {
        int event_id PK
        text title UK
    }
    mission {
        int mission_id PK
        int event_id FK
    }
    team {
        int team_id PK
        int event_id FK
    }
    participation {
        int participation_id PK
        int member_id FK
        int team_id FK
        int mission_id FK
    }
    coupon {
        int coupon_id PK
        int member_id FK
        int event_id FK
        text code UK
    }
```

## 키와 관계 한눈에

| 테이블 (행 수) | 기본 키 | 외래 키 → 관계 |
| --- | --- | --- |
| `member` (12) | member_id | 없음 (예약·참여·쿠폰의 부모) |
| `seat` (10) | seat_id | 없음 (예약의 부모) |
| `reservation` (20) | reservation_id | member_id (member 1:N), seat_id (seat 1:N) |
| `payment` (12) | payment_id | reservation_id (1:0~1), coupon_id (0~1:0~1) |
| `event` (10) | event_id | 없음 (미션·팀·쿠폰의 부모) |
| `mission` (12) | mission_id | event_id (event 1:N) |
| `team` (10) | team_id | event_id (event 1:N) |
| `participation` (16) | participation_id | member_id, team_id, mission_id (각 1:N) |
| `coupon` (10) | coupon_id | member_id, event_id (각 1:N) |

## 가장 중요한 제약

**선택: 외래 키** (`reservation.member_id → member`)

✏️ 선택 이유 초안: 다른 위반은 값만 봐도 이상한 경우가 많지만, 없는 회원의 예약은 **오류 없이 저장되고 조회에서 조용히 사라져** 늦게 발견됩니다.

```text
[ON] 없는 회원 999의 예약 → 거부: FOREIGN KEY constraint failed
      확정 예약 수 12 / 이름이 붙은 좌석 배정표 12행
[OFF] 없는 회원 999의 예약 → 저장됨
      확정 예약 수 13 / 이름이 붙은 좌석 배정표 12행
```

검사를 끄면 확정 예약은 13건인데 좌석 배정표에는 12행만 나옵니다. 주인 없는 예약 1건이 좌석은 차지하면서 배정표에서는 보이지 않습니다. SQLite는 검사가 **꺼진 채 시작**하므로 연결할 때마다 `PRAGMA foreign_keys = ON`이 필요합니다.

## 업무 질문이 설계에 준 영향

사용 대상은 사장님과 직원입니다.

| 업무 질문 | 그 질문 때문에 필요한 설계 | 없으면 생기는 일 | 쿼리 |
| --- | --- | --- | --- |
| 1. 급한 대기 예약 | `reservation.status`, `start_at` | 대기와 확정을 구별할 수 없음 | Q1 |
| 2. 비싼 스터디룸 | 좌석을 `seat` 표로 분리, `seat_type`, `hourly_price` | 가격이 예약마다 반복됨 | Q2 |
| 3. 당일 좌석 배정표 | 예약에 `member_id`, `seat_id` | 이름과 좌석을 연결할 수 없음 | Q3 |
| 4·5. 이용 고객과 전체 명단 | 회원을 예약과 별도 표로 | 예약 없는 회원을 저장할 곳이 없음 | Q4, Q5 |
| 6. 좌석 종류별 매출 | 결제를 `payment` 표로 분리, 예약과 연결 | 결제 안 한 예약이 매출에 섞임 | Q6 |
| 7. 미션 참여와 정답률 | 참여를 `participation`으로, `is_correct` 0/1 | 미션 표에는 사람별 결과를 담을 수 없음 | Q7 |
| 8. 예약 없는 회원 | 회원 표가 예약과 독립 | 쿠폰 보낼 대상을 못 찾음 | Q8 |

## 테이블을 이렇게 나눈 이유 (직접 작성)

> ✏️ 아래는 초안입니다. **본인 말로 고쳐 쓴 뒤 이 안내 줄을 지우세요.**

- 회원 연락처를 예약마다 적으면 바뀔 때 여러 곳을 고쳐야 해서, 회원 표에 한 번만 저장했습니다.
- 예약했다고 모두 결제하는 것은 아니어서, 예약과 결제를 나눴습니다.
- 이벤트 하나에 미션이 여러 개라서, 이벤트와 미션을 나눴습니다.

## 다른 데이터베이스에서 달라지는 점

| 항목 | SQLite | MySQL / PostgreSQL |
| --- | --- | --- |
| 외래 키 검사 | `PRAGMA foreign_keys = ON` 필요 | 기본으로 검사 (MySQL은 InnoDB) |
| 날짜 | `TEXT`로 저장 | `DATE`, `DATETIME`/`TIMESTAMP` |
| 번호 자동 증가 | `INTEGER PRIMARY KEY` | `AUTO_INCREMENT` / `GENERATED ... AS IDENTITY` |
| 행 수 제한 | `LIMIT` | `LIMIT` (같음) |

## 아직 막지 못하는 것

- 같은 좌석의 예약 시간이 서로 겹치는 것
- 참여 기록의 팀과 미션이 서로 다른 이벤트인 것

이 두 가지는 테이블 제약만으로는 막기 어렵습니다. 이후 6-3에서 프로그램 코드로 검사할 수 있습니다.

## 보너스 과제

인덱스 전후 실행 계획, 조인과 서브쿼리 비교: [bonus.md](bonus.md) (`python bonus.py`)

## 발표 자료

- 발표자료: [docs/발표자료.md](docs/발표자료.md)
- 시연 시나리오: [docs/시연시나리오.md](docs/시연시나리오.md)
