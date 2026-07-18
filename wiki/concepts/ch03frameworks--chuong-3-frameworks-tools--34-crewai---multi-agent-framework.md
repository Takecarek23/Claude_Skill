# wiki

## 3.4 CrewAI – Multi-Agent Framework  
CrewAI cho phép tạo "đội ngũ" agent phân công vai trò rõ ràng.  
3.4.1 Các thành phần
- Agent  : có role, goal, backstory, tools riêng
- Task   : nhiệm vụ cụ thể, giao cho một agent
- Crew   : tập hợp agents + tasks + quy trình làm việc
- Process: sequential (tuần tự) hoặc hierarchical (phân cấp)  
3.4.2 Ví dụ: Crew phân tích thị trường
from crewai import Agent, Task, Crew, Process  
researcher = Agent(
role="Nhà nghiên cứu thị trường",
goal="Thu thập dữ liệu thị trường AI Việt Nam năm 2025",
backstory="Chuyên gia phân tích với 10 năm kinh nghiệm",
tools=[web_search_tool],
llm=claude_model
)  
analyst = Agent(
role="Nhà phân tích tài chính",
goal="Phân tích dữ liệu và đưa ra khuyến nghị đầu tư",
backstory="CFA với kinh nghiệm định giá startup công nghệ",
llm=claude_model
)  
task1 = Task(
description="Nghiên cứu top 10 startup AI tại Việt Nam",
agent=researcher,
expected_output="Báo cáo tóm tắt dạng markdown"
)  
task2 = Task(
description="Phân tích tiềm năng của từng startup",
agent=analyst,
expected_output="Ma trận so sánh và top 3 khuyến nghị"
)  
crew = Crew(
agents=[researcher, analyst],
tasks=[task1, task2],
process=Process.sequential,
verbose=True
)
result = crew.kickoff()  

## 3.4.3 Khi nào dùng CrewAI?
✓ Bài toán có thể chia thành vai trò chuyên biệt
✓ Cần nhiều agent làm việc song song hoặc tuần tự
✓ Muốn code dễ đọc, dễ bảo trì
✗ Không phù hợp khi cần kiểm soát luồng chính xác → dùng LangGraph