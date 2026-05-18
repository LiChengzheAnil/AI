# AI
所有AI相关尝试

## 马拉松成绩证书编辑工具

`edit_certificate.py` 用于自动修改马拉松成绩证书图片上的文字。

### 修改内容
- 参赛号码：C03406 → C3406
- 性别排名（枪声成绩）：64 → 122
- 性别排名（净计时成绩）：64 → 122

### 使用方法

```bash
# 基本用法（自动生成 xxx_modified.jpg）
python edit_certificate.py certificate.jpg

# 指定输出路径
python edit_certificate.py certificate.jpg output.jpg

# 调试模式（生成标注了编辑区域的参考图）
python edit_certificate.py certificate.jpg --debug
```

### 依赖
```bash
pip install Pillow
```
