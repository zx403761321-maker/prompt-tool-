# AI 生图提示词生成器

输入简单的中文想法，调用 DeepSeek API 生成 Stable Diffusion / Midjourney 规范英文提示词。

## 快速开始

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 设置 API Key
export DEEPSEEK_API_KEY="你的DeepSeek API Key"

# 3. 启动服务
uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

打开浏览器访问 **http://localhost:8000**

## 提示词维度

- **Subject** — 主体描述
- **Environment** — 环境背景
- **Lighting** — 光线
- **Style** — 风格
- **Quality** — 画质

## API

```bash
curl -X POST http://localhost:8000/api/generate \
  -H "Content-Type: application/json" \
  -d '{"idea": "一只在星空下弹吉他的狐狸"}'
```
