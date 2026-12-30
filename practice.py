"""Short backend/AX exercises. Only record measurements after doing the work."""
import re

# Topic match, title, reference, assignment, evidence, interview question, reasoning
LESSONS = [
    (r"agent|automation|workflow|에이전트|자동화|도구 호출",
     "자동화 작업의 중복 실행 막기", "https://github.com/testcontainers/testcontainers-java",
     "가상 신청서에 요청 ID를 붙이고 같은 ID로 등록 API를 두 번 동시에 호출한다. DB에 고유 제약을 걸기 전후를 비교한다.",
     "요청 수와 실제 저장 건수, 중복 요청의 응답 코드를 표로 남긴다.",
     "DB에는 한 번만 저장됐는데 외부 알림이 두 번 나갔다면 어떻게 고칠까요?",
     "DB 트랜잭션의 범위와 외부 호출의 경계를 나눠 설명하고, 발송 기록과 수신 측 중복 제거를 함께 검토한다."),
    (r"retriev|search|embedding|vector|\bRAG\b|검색|벡터|문서",
     "검색 증강 생성(RAG)의 실패 원인 분리", "https://github.com/pgvector/pgvector",
     "공개 문서 5개에서 근거가 명확한 질문 10개를 만든다. 키워드 검색과 벡터 검색에 같은 질문을 넣고 상위 3개 결과를 대조한다.",
     "정답 문서를 찾은 비율과 문서를 찾고도 답을 틀린 사례를 따로 기록한다.",
     "모델을 교체하기 전에 검색 단계부터 점검하는 이유는 무엇인가요?",
     "정답 근거가 누락된 경우와 근거를 잘못 해석한 경우에 각각 어떤 개선이 필요한지 사례로 설명한다."),
    (r"latency|throughput|inferenc|serving|추론|지연|처리량|GPU",
     "모델 API의 동시 처리 한계 측정", "https://github.com/grafana/k6",
     "로컬 API에 입력 길이와 출력 상한을 고정하고 예열한 뒤 동시 요청 1개와 4개로 각각 100건을 보낸다.",
     "초당 성공 건수, 오류율, p95(요청의 95%가 완료된 시간)를 한 표에 담는다.",
     "처리량이 늘었는데 사용자가 더 느리다고 한다면 무엇을 확인할까요?",
     "대기 시간과 실제 생성 시간을 분리하고, 긴 요청이 짧은 요청을 지연시키는지 확인한다."),
    (r"eval|benchmark|quality|accuracy|평가|정확|벤치마크",
     "AI 업무 분류의 도입 기준 세우기", "https://github.com/promptfoo/promptfoo",
     "가상 문의 20건에 정답을 붙인다. 규칙 기반 분류와 LLM 분류를 비교하고 애매한 문의는 사람에게 넘기는 조건을 정한다.",
     "자동 처리율, 잘못 자동 처리한 건수, 사람이 검토한 건수와 걸린 시간을 함께 기록한다.",
     "정확도가 올랐는데 업무 시간이 늘어난 이유는 무엇일까요?",
     "오분류 복구 비용과 검토 대기 시간을 나누고 자동화 기준을 어떻게 조정할지 말한다."),
    (r"api|reliab|timeout|rate limit|장애|복구|호출",
     "외부 API 장애 시 재시도 설계", "https://github.com/resilience4j/resilience4j",
     "모의 서버에서 400과 503을 순서대로 재현한다. 읽기 요청에 최대 재시도 횟수와 전체 시간 제한을 둔다.",
     "오류별 호출 횟수와 최종 응답 시간을 기록하고 무한 재시도를 막은 방법을 남긴다.",
     "클라이언트와 서버가 모두 재시도하면 어떤 문제가 생길까요?",
     "각 계층에서 총 3번씩 시도하면 하위 요청이 최대 9번까지 불어날 수 있다. 재시도를 맡을 계층과 시간 예산을 정한다."),
    (r"json|extract|structured|파싱|추출|양식",
     "LLM 출력을 저장하기 전 검증하기", "https://github.com/spring-projects/spring-ai",
     "가상 견적서에서 금액·통화·결제 주기를 추출한다. 필수값 누락, 음수, 잘못된 통화 코드를 넣어 검토 대기로 보내는지 확인한다.",
     "JSON 파싱 성공률과 업무 규칙 통과율을 구분하고 잘못 저장된 행 수를 남긴다.",
     "JSON 형식이 맞아도 자동으로 저장하면 안 되는 경우는 무엇인가요?",
     "필드 타입과 업무 의미의 차이를 예로 들고 재검토와 이력 추적 절차를 설명한다."),
    (r"observ|trac|monitor|로그|모니터링",
     "느린 AI 요청의 병목 찾기", "https://github.com/open-telemetry/opentelemetry-java-instrumentation",
     "로컬 서비스의 DB 조회와 모의 모델 호출에 각각 지연을 넣는다. 요청 ID로 각 구간의 소요 시간을 추적한다.",
     "지연 전후의 실행 흐름을 캡처하고 입력 원문 없이 원인을 확인할 수 있는 필드를 정리한다.",
     "로그에 사용자 질문을 저장하지 않고도 장애를 조사할 수 있을까요?",
     "요청 ID, 모델 버전, 입력 길이, 오류 코드, 구간별 소요 시간이 각각 어떤 판단에 필요한지 설명한다."),
]


def practice(items, reports):
    def score(lesson):
        age = next((i for i, doc in enumerate(reports) if lesson[1] in doc), len(reports))
        matches = sum(bool(re.search(lesson[0], item[1], re.I)) for item in items)
        return age >= 5, matches, age

    pattern, title, link, task, evidence, question, answer = max(LESSONS, key=score)
    related = next((i for i, item in enumerate(items, 1) if re.search(pattern, item[1], re.I)), None)
    caption = f"뉴스 {related}번과 연결한 실습" if related else "백엔드·AX 기본기"
    return f"""## 오늘의 실무 스킬 · {title}

{caption} · [참고 프로젝트]({link})

1. **실습**  {task}
2. **포트폴리오에 남길 것**  {evidence}

**면접 질문**  {question}

<details>
<summary>답변 방향 보기</summary>

{answer}

</details>
"""
