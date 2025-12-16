# 수정 사항 기록

이 문서는 YouTube Short Maker 프로젝트에서 발생한 오류들과 그 해결 방법을 기록합니다.

## 수정 일지

### 1. PowerShell 가상환경 활성화 오류

**문제:**
```powershell
source .venv/bin/activate
# 오류: 'source' 용어가 cmdlet, 함수, 스크립트 파일 또는 실행할 수 있는 프로그램 이름으로 인식되지 않습니다.
```

**해결:**
- Windows PowerShell에서는 `source` 명령어가 없습니다.
- 대신 다음 명령어를 사용합니다:
  ```powershell
  . .venv\Scripts\Activate.ps1
  # 또는
  .\.venv\Scripts\Activate.ps1
  ```

**참고:**
- Linux/Mac: `source .venv/bin/activate`
- Windows PowerShell: `. .venv\Scripts\Activate.ps1`
- Windows CMD: `.venv\Scripts\activate.bat`

---

### 2. Import 경로 오류 수정

**문제:**
```python
from google.adk.lite_llm import LiteLlm
# ImportError: No module named 'google.adk.lite_llm'
```

**해결:**
올바른 import 경로로 수정:
```python
from google.adk.models import LiteLlm
```

**수정된 파일:**
- `youtube_shorts_maker/agent.py`
- `youtube_shorts_maker/sub_agents/content_planner/agent.py`

---

### 3. 비어있는 파일들 재작성

#### 3.1 `youtube_shorts_maker/prompt.py`

**문제:** 파일이 비어있어서 import 오류 발생

**해결:** 다음 내용 추가:
- `SHORT_PRODUCER_DESCRIPTION`: YouTube Shorts 생성을 위한 메인 에이전트 설명
- `SHORTS_PRODUCER_PROMPT`: 5단계 워크플로우를 포함한 상세 프롬프트

#### 3.2 `youtube_shorts_maker/sub_agents/content_planner/prompt.py`

**문제:** 파일이 비어있어서 import 오류 발생

**해결:** 다음 내용 추가:
- `CONTENT_PLANNER_DESCRIPTION`: 콘텐츠 계획 에이전트 설명
- `CONTENT_PLANNER_PROMPT`: 구조화된 콘텐츠 계획 생성을 위한 프롬프트

#### 3.3 `youtube_shorts_maker/sub_agents/content_planner/models.py`

**문제:** 파일이 비어있고 오타가 있음

**해결:**
- `SceneOutput` 모델 재작성
- `ContentPlanOutput` 모델 재작성
- 오타 수정:
  - `dexcription` → `description`
  - 공백 형식 통일 (`=Field` → `= Field`)

---

### 4. 잘못된 Import 제거

**문제:**
```python
from typing import list
# ImportError: cannot import name 'list' from 'typing'
```

**해결:**
- Python 3.9+에서는 `list`가 내장 타입이므로 `typing`에서 import할 필요가 없습니다.
- 해당 import 라인 제거

**수정된 파일:**
- `youtube_shorts_maker/sub_agents/content_planner/agent.py`

---

### 5. JSON 스키마 오류 수정

**문제:**
```
litellm.BadRequestError: OpenAIException - Invalid schema for response_format 'ContentPlanOutput': 
In context=(), 'additionalProperties' is required to be supplied and to be false.
```

**원인:**
- OpenAI API는 JSON 스키마에 `additionalProperties: false`를 요구합니다.
- Pydantic 모델의 기본 JSON 스키마에는 이 속성이 포함되지 않았습니다.

**해결:**
Pydantic 모델에 `ConfigDict(extra='forbid')` 추가:

```python
from pydantic import BaseModel, Field, ConfigDict

class SceneOutput(BaseModel):
    model_config = ConfigDict(extra='forbid')
    # ... 필드 정의 ...

class ContentPlanOutput(BaseModel):
    model_config = ConfigDict(extra='forbid')
    # ... 필드 정의 ...
```

**효과:**
- JSON 스키마에 `additionalProperties: false`가 자동으로 포함됨
- OpenAI API 호출 시 오류 해결

**수정된 파일:**
- `youtube_shorts_maker/sub_agents/content_planner/models.py`

---

## 최종 검증

모든 수정 후 다음 명령어로 검증:

```python
from youtube_shorts_maker.agent import root_agent
print('Root agent loaded successfully!')
print('Agent name:', root_agent.name)
```

**결과:**
- ✅ 모든 import 오류 해결
- ✅ 모든 파일이 정상적으로 로드됨
- ✅ `root_agent`가 성공적으로 생성됨
- ✅ Linter 오류 없음
- ✅ OpenAI API 호출 시 JSON 스키마 오류 해결

---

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

---

## 주요 의존성

- `google-adk>=1.12.0`: Google ADK 에이전트 프레임워크
- `google-genai>=1.31.0`: Google GenAI
- `litellm>=1.76.0`: LLM 통합 라이브러리
- `openai>=1.101.0`: OpenAI API 클라이언트
- `pydantic>=2.12.5`: 데이터 검증 및 스키마 생성

---

## 참고 사항

1. **가상환경 활성화:** Windows PowerShell에서는 `. .venv\Scripts\Activate.ps1` 사용
2. **Import 경로:** `LiteLlm`은 `google.adk.models`에서 import
3. **Pydantic 모델:** OpenAI API와 호환되도록 `ConfigDict(extra='forbid')` 필수
4. **파일 저장:** IDE에서 파일을 편집한 후 반드시 저장해야 import가 정상 작동합니다.

