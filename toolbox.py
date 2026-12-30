"""Project name, upstream repository, purpose and suggested exercises."""
PROJECTS = {
    "개발 도구": [
        ("n8n", "n8n-io/n8n", "여러 서비스의 작업을 순서대로 연결해 반복 업무를 자동화한다.",
         "새 RSS 글이 올라오면 주소로 중복을 걸러 제목과 링크만 시트에 쌓아 보세요."),
        ("Promptfoo", "promptfoo/promptfoo", "같은 질문으로 여러 모델과 프롬프트의 답변을 비교한다.",
         "질문 10개에 대해 프롬프트 변경 전후의 JSON 형식 준수율을 비교해 보세요."),
        ("Ollama", "ollama/ollama", "로컬에서 언어 모델을 내려받아 실행하고 API로 호출한다.",
         "같은 문서를 크기가 다른 두 모델로 요약해 응답 시간과 빠진 정보를 비교해 보세요."),
        ("Open WebUI", "open-webui/open-webui", "브라우저에서 여러 모델과 대화할 수 있는 화면을 제공한다.",
         "테스트용 모델 두 개를 연결하고 같은 질문의 답변을 나란히 검토해 보세요."),
    ],
    "플러그인·MCP": [
        ("Playwright MCP", "microsoft/playwright-mcp", "AI 에이전트가 브라우저의 버튼과 입력란을 찾아 조작하도록 연결한다.",
         "테스트 페이지에서 필수 입력란을 비우고 제출했을 때 오류 안내가 표시되는지 확인해 보세요."),
        ("Chrome DevTools MCP", "ChromeDevTools/chrome-devtools-mcp", "AI 도구가 Chrome의 콘솔과 네트워크 기록을 살펴볼 수 있게 한다.",
         "느린 화면을 열고 응답 시간이 긴 요청과 콘솔 오류를 함께 정리해 보세요."),
        ("Cline", "cline/cline", "편집기에서 코드 탐색과 수정 작업을 돕는 코딩 에이전트다.",
         "작은 버그 하나의 원인과 수정 계획을 먼저 묻고, 제안된 변경 내역을 검토해 보세요."),
        ("Continue", "continuedev/continue", "코드 편집기에서 AI와 함께 소스 코드를 읽고 수정할 수 있다.",
         "낯선 프로젝트에서 API 요청이 처리되는 순서를 파일명과 함수명으로 정리해 보세요."),
    ],
    "구현 기술": [
        ("llama.cpp", "ggml-org/llama.cpp", "GGUF 형식의 모델을 CPU나 GPU에서 실행하는 추론 엔진이다.",
         "같은 모델의 4비트와 8비트 버전으로 메모리 사용량과 초당 생성 토큰 수를 비교해 보세요."),
        ("LangGraph", "langchain-ai/langgraph", "작업 단계를 연결하고 중간 상태를 저장해 중단한 지점부터 이어갈 수 있다.",
         "문서 요약 후 사람의 승인을 기다렸다가 승인된 문서만 저장하는 흐름을 만들어 보세요."),
        ("vLLM", "vllm-project/vllm", "여러 사용자의 생성 요청을 묶어 GPU에서 처리하는 모델 서빙 엔진이다.",
         "같은 길이의 요청을 1개와 4개씩 보내 첫 응답 시간과 전체 처리량을 비교해 보세요."),
        ("Transformers", "huggingface/transformers", "공개 모델과 전처리 도구를 공통 인터페이스로 불러오는 라이브러리다.",
         "같은 한국어 문장을 두 모델의 토크나이저로 나눠 입력 토큰 수를 비교해 보세요."),
    ],
}

RELEASE_FEEDS = {
    name: f"https://github.com/{repo}/releases.atom"
    for projects in PROJECTS.values() for name, repo, *_ in projects
}
