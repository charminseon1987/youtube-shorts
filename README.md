# YouTube Short Maker

YouTube Shorts 비디오(9:16 세로 형식)를 자동으로 생성하는 AI 에이전트 시스템입니다.

## 개요

이 프로젝트는 Google ADK(Agent Development Kit)를 사용하여 YouTube Shorts 비디오를 생성하는 멀티 에이전트 시스템입니다. 메인 에이전트가 여러 서브 에이전트를 조율하여 콘텐츠 계획, 에셋 생성, 비디오 조립을 수행합니다.

## 주요 기능

- **5단계 워크플로우:**
  1. 사용자 입력 및 요구사항 수집
  2. 콘텐츠 계획 (ContentPlannerAgent)
  3. 에셋 생성 (AssetGeneratorAgent) - 향후 구현 예정
  4. 비디오 조립 (VideoAssemblerAgent) - 향후 구현 예정
  5. 최종 결과물 전달

- **구조화된 콘텐츠 계획:**
  - 장면별 나레이션
  - 시각적 설명
  - 임베디드 텍스트 및 위치 정보
  - 타이밍 정보

## 프로젝트 구조

```
youtube-short-maker/
├── youtube_shorts_maker/
│   ├── __init__.py
│   ├── agent.py                    # 메인 에이전트 (root_agent)
│   ├── prompt.py                   # 메인 에이전트 프롬프트
│   └── sub_agents/
│       └── content_planner/
│           ├── agent.py            # 콘텐츠 계획 에이전트
│           ├── models.py           # Pydantic 모델 정의
│           └── prompt.py           # 콘텐츠 계획 프롬프트
├── main.py
├── pyproject.toml
└── README.md
```

## 설치

### 요구사항

- Python >= 3.12
- uv (패키지 관리자)

### 설치 단계

1. 저장소 클론:
```bash
git clone <repository-url>
cd youtube-short-maker
```

2. 가상환경 생성 및 활성화:

**Windows PowerShell:**
```powershell
uv venv
. .venv\Scripts\Activate.ps1
```

**Linux/Mac:**
```bash
uv venv
source .venv/bin/activate
```

3. 의존성 설치:
```bash
uv pip install -e .
```

4. 환경 변수 설정:
`.env` 파일을 생성하고 필요한 API 키를 설정하세요:
```
OPENAI_API_KEY=your_api_key_here
```

## 사용 방법

### ADK 웹 서버 실행

```bash
adk web youtube_shorts_maker
```

웹 인터페이스에서 에이전트와 상호작용할 수 있습니다.

### Python에서 직접 사용

```python
from youtube_shorts_maker.agent import root_agent

# 에이전트 실행
# (구체적인 사용 예시는 구현에 따라 다를 수 있습니다)
```

## 에이전트 구조

### ShortsProducerAgent (메인 에이전트)

- **역할:** 전체 비디오 생성 프로세스 조율
- **기능:**
  - 사용자 요구사항 수집
  - 서브 에이전트 순차 호출
  - 진행 상황 업데이트
  - 오류 처리

### ContentPlannerAgent (서브 에이전트)

- **역할:** 구조화된 콘텐츠 계획 생성
- **출력:** `ContentPlanOutput` (JSON 형식)
  - `topic`: 비디오 주제
  - `total_duration`: 총 재생 시간 (초, 최대 20초)
  - `scenes`: 장면 목록
    - `id`: 장면 번호
    - `narration`: 나레이션 텍스트
    - `visual_description`: 이미지 생성용 상세 설명
    - `embedded_text`: 이미지에 오버레이할 텍스트
    - `embedded_text_location`: 텍스트 위치

## 의존성

주요 의존성은 `pyproject.toml`에 정의되어 있습니다:

- `google-adk>=1.12.0`: Google ADK 에이전트 프레임워크
- `google-genai>=1.31.0`: Google GenAI
- `litellm>=1.76.0`: LLM 통합 라이브러리
- `openai>=1.101.0`: OpenAI API 클라이언트

## 개발 참고사항

### Import 경로

- `LiteLlm`은 `google.adk.models`에서 import합니다:
  ```python
  from google.adk.models import LiteLlm
  ```

### Pydantic 모델 설정

OpenAI API와 호환되도록 Pydantic 모델에 `ConfigDict(extra='forbid')`를 설정해야 합니다:

```python
from pydantic import BaseModel, ConfigDict

class MyModel(BaseModel):
    model_config = ConfigDict(extra='forbid')
    # ... 필드 정의 ...
```

### 파일 저장

IDE에서 파일을 편집한 후 반드시 저장해야 import가 정상 작동합니다.

## 문제 해결

자세한 수정 사항은 [FIXES.md](FIXES.md)를 참조하세요.

## 라이선스

(라이선스 정보를 여기에 추가하세요)

## 기여

(기여 가이드라인을 여기에 추가하세요)

