# Agent Observability & Production

4.5.1 Tracing
Ghi lại toàn bộ "luồng suy nghĩ" của agent:
- Mỗi LLM call: input, output, latency, cost
- Mỗi tool call: tên, tham số, kết quả
- Toàn bộ conversation history  
Tools:
- LangSmith : tích hợp sẵn với LangChain/LangGraph
- Langfuse   : open-source, self-host được
- Arize AI   : enterprise, ML observability  

4.5.2 Cost Optimization
Agent tiêu thụ nhiều token hơn chatbot thông thường:
Chiến lược tiết kiệm:
(a) Dùng model nhỏ cho subtask đơn giản
(b) Cache kết quả tool call (nếu idempotent)
(c) Tóm tắt conversation history thay vì lưu full
(d) Giới hạn max_iterations của agent
(e) Dùng batching cho xử lý bulk  

4.5.3 Async và Concurrency
Chạy nhiều agent parallel để giảm latency:  
import asyncio  
async def run_agents_parallel(tasks):
results = await asyncio.gather(*[
agent.ainvoke(task) for task in tasks
])
return results  

4.5.4 Deployment Patterns
(a) Serverless (Lambda, Cloud Functions)
→ Phù hợp: event-driven, bursty workload  
(b) Containerized (Docker + Kubernetes)
→ Phù hợp: sustained workload, cần scaling  
(c) Dedicated GPU (Modal, RunPod)
→ Phù hợp: dùng local LLM  
(d) Queue-based (Celery + Redis)
→ Phù hợp: long-running agent task