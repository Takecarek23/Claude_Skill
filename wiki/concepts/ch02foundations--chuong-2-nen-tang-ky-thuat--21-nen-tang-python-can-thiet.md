# Nền tảng Python cần thiết cho Agent AI

## Khái quát

Python là ngôn ngữ lập trình phổ biến nhất được sử dụng trong sự phát triển của Agent AI. Các kỹ năng cơ bản và thư viện cần thiết được giới thiệu sau đây.

### 2.1.1 Python cơ bản (bắt buộc)

#### OOP

- **Kế thừa**: `class Child(BaseClass):`
- **Decorator**: `@decorator_name`
- **Dataclass**: `from dataclasses import dataclass @dataclass`
- **Async/await**

#### Async/await

- **asyncio**: `import asyncio from asyncio`
- **aiohttp**: `import aiohttp from aiohttp`

#### Type hints

- **typing module**: `from typing import List Dict`

#### Environment management

- **venv**: `python -m venv myenv` 
- **dotenv**: `load_dotenv()` 
- **quản lý secrets**: `secrets.token_urlsafe(size=16)` 

### 2.1.2 Thư viện cần thiết

- **requests / httpx** : Gọi API REST
    ```python
import requests from 'requests'
```

- **pydantic** : Validate và parse dữ liệu có cấu trúc
    ```python
from pydantic import BaseModel, validator
```

- **json / yaml**: Xử lý config và output của LLM
    ```python
import json from 'json'
import yaml from 'yaml'
```

- **logging**: Ghi log hành động của agent
    ```python
import logging from 'logging'
```
### Ví dụ: Gọi Anthropic API thủ công (không dùng framework)

```python
import anthropic from 'anthropic';
client = anthropic.Anthropic(api_key="sk-ant-...") 
message = client.messages.create(
model="claude-sonnet-4-6",
max_tokens=1024,
messages=[{"role": "user", "content": "Tóm tắt bài báo sau: ..."}]
)
print(message.content[0].text);
```