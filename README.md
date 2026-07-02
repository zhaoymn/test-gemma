# test-gemma

`google/gemma-4-12B-it` 模型权重及配套文件的 GitHub Release 镜像，供无法访问 Hugging Face 的内网环境下载。

## 模型信息

- **来源**: https://huggingface.co/google/gemma-4-12B-it
- **Release 标签**: `v1.0.0`
- **分片大小**: 1.9 GiB（约 2.04 GB）/ 片
- **分片数量**: 12

## 下载

从 [Releases](https://github.com/zhaoymn/test-gemma/releases/tag/v1.0.0) 下载以下文件：

- `gemma-4-12B-it.tar.part001` ~ `gemma-4-12B-it.tar.part012`
- `manifest.json`
- `restore.py`

## 还原模型

```bash
# 1. 将所有分片和 manifest.json、restore.py 放在同一目录，例如 ./chunks
mkdir chunks
# 下载 release 资源到 chunks/

# 2. 合并并解压
python restore.py --chunks-dir ./chunks --output-dir ./gemma-4-12B-it
```

还原完成后，`gemma-4-12B-it/` 目录包含完整模型文件，可直接用于 transformers / vLLM 等框架加载。

## 手动合并（可选）

```bash
# Linux / macOS
cat gemma-4-12B-it.tar.part* > gemma-4-12B-it.tar
tar -xf gemma-4-12B-it.tar
```

```powershell
# Windows PowerShell
Get-ChildItem gemma-4-12B-it.tar.part* | Sort-Object Name | ForEach-Object {
    Get-Content $_.FullName -Encoding Byte -ReadCount 0 | Set-Content -Path gemma-4-12B-it.tar -Append -Encoding Byte
}
tar -xf gemma-4-12B-it.tar
```

## 文件清单

| 文件 | 说明 |
|------|------|
| `model.safetensors` | 模型权重 (~23.9 GB) |
| `config.json` | 模型配置 |
| `tokenizer.json` | 分词器 |
| `tokenizer_config.json` | 分词器配置 |
| `generation_config.json` | 生成配置 |
| `processor_config.json` | 处理器配置 |
| `chat_template.jinja` | 对话模板 |
| `README.md` | 原始模型说明 |

## 校验

`manifest.json` 包含每个分片及完整 tar 包的 SHA256 校验和。`restore.py` 会在合并时自动校验。
