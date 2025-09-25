# 从零搭建一个 LLM+MCP+RAG
***
项目参考视频和代码:
> https://www.bilibili.com/video/BV1dcRqYuECf?vd_source=112598388b1023a555cd258bec8b9ba6
> https://github.com/wensm77/mcp_agent/tree/main

使用国产Kimi开源模型,实现极简 LLM+MCP+RAG 客户端。<br>
1.将知识库集成为 KnowledgeMCPClient 自定义 MCP 工具模块大模型自己决定是否调用。<br>
2.不依赖高级框架(langChain,langGraph),更好的了解底层原理。<br>
3.采用异步开发,了解异步开发的逻辑和流程。

## Step 1. 搭建 chatBot 模型
***
选择合适的大语言模型, 提供模型名字 API 和 baseurl, 这里使用 Kimi做演示: <br>
> model= "kimi-k2-0905-preview" <br>
> API = "Your_API"<br>
> baseurl = "https://api.moonshot.cn/v1"<br>

将上述参数替换成想要 LLM 即可。
## Step 2. 搭建 MCP 
***
MCP 层的作用是创建可以供大模型使用的工具函数。例如 MCP 官方的网页抓取函数和文件读写函数等。
> fetchMcp = MCPClient("fetch", "uvx", ['mcp-server-fetch'])<br>
> fileMCP = MCPClient("file", command="npx", args=['-y', '@modelcontextprotocol/server-filesystem', current_dir])

## Step 3. 搭建 Agent
***
Agent 的作用是连接 chatBot 和 MCP, 在这里会告知 ChatBot 可以调用的工具有那些。
> 对话: Agent.invoke

## Step 4. VectorStore 模块
***
极简版的内存向量数据库,用于RAG检索阶段,可以储存查询向量。
> 储存: VectorStore.addEmbedding <br>
> 查询: VectorStore.search

## Step 5. EmbeddingRetriever 模块
***
选取 embedding 模型<br> 
up主邀请码: x771DtAF <br>
本作者邀请码: qU0Xox7P
>https://account.siliconflow.cn/zh/login?redirect=https%3A%2F%2Fcloud.siliconflow.cn%2Fme%2Fmodels%3F

项目实例采用 BAAI/bge-large-zh-v1.5 嵌入模型,该模块可以嵌入知识库,查询知识库中余弦相似度近的文本。
> 知识库嵌入: EmbeddingRetriever.embedDocument <br>
> 文本查询: EmbeddingRetriever.retrieve

# Step 6. KnowledgeMCPClient
***
该模块自定义知识库查询工具,让 Agent 在对话过程中自动决定是否需要检索本地知识库。
>知识库路径: knowledge_dir = os.path.join(os.getcwd(), "knowledge") <br>
>知识库文档: Agent 爬取的 NBA.md 文档

# 代码能达到的效果
### 对话展示
![图片](./png/img1.png)
### 工具调用展示
![图片](./png/img2.png)
### 爬取文档展示
![图片](./png/img3.png)
### RAG 调用本地知识库
![图片](./png/img4.png)
### 回复
![图片](./png/img5.png)
# 享受搭建的乐趣吧！