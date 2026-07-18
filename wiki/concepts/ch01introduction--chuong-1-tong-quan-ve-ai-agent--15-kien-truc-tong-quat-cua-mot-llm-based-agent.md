# Kiến trúc tổng quát của một LLM-based Agent

LLM Core (Brain – Reasoning Engine)
------------------------------------

*   LLM Core là phần "trái tim" của LLM-based Agent, chịu trách nhiệm thực hiện các công việc reasoning và logic.
*   Nó sử dụng các kỹ thuật máy học tiên tiến để xử lý thông tin và đưa ra quyết định.

Memory
--------

*   Memory là bộ nhớ quan trọng của LLM-based Agent, nơi lưu trữ tất cả kiến thức và kinh nghiệm được thu thập.
*   Bộ nhớ bao gồm cả short-term (dưới 24 giờ) và long-term (trên 24 giờ), cho phép agent linh hoạt xử lý thông tin.

Tools
-----

*   Tools là bộ công cụ hỗ trợ LLM-based Agent trong việc thực hiện các nhiệm vụ.
*   Các công cụ bao gồm web search, code executor, file I/O, và API calls.

Planning Module
----------------

*   Planning Module là phần của LLM-based Agent chịu trách nhiệm phân tích tình huống và đưa ra kế hoạch hành động.
*   Nó sử dụng các kỹ thuật như task decompose, reAct / CoT, và self-reflection để tạo ra kế hoạch hiệu quả.