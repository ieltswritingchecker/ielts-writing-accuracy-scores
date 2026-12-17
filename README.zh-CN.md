# 雅思写作评分准确率：四款工具对73篇官方评分作文的打分

[English](README.md)

这份数据记录了四款工具的评分与雅思官方评分相差多少。四款工具是 IELTS Writing Checker、ChatGPT、Engnovate 和 Writing9。测试用了73篇有官方分数的作文，每篇占一行。

数据由 [IELTS Writing Checker](https://ieltswritingchecker.org/zh-CN/) 发布，它也是参加测试的四款工具之一。我们公开每一篇的分数，方便你自己核对。完整的测试方法见[准确率研究](https://ieltswritingchecker.org/zh-CN/blog/ielts-writing-checker-accuracy-study)。

## 结果

| 工具 | 平均误差 | 误差不超过0.5分 | 误差不超过1分 | 平均偏差 |
| --- | --- | --- | --- | --- |
| IELTS Writing Checker | 0.49 | 79.0%（219次中173次） | 90.0%（219次中197次） | -0.14 |
| ChatGPT | 0.69 | 61.6%（73次中45次） | 84.9%（73次中62次） | -0.58 |
| Engnovate | 0.90 | 38.4%（73次中28次） | 78.1%（73次中57次） | -0.84 |
| Writing9 | 1.62 | 24.7%（73次中18次） | 41.1%（73次中30次） | -1.44 |

- **平均误差：**平均每次与官方分数相差多少分，越低越好。
- **平均偏差：**工具分数减去官方分数。低于0，说明工具的分数平均偏低。
- IELTS Writing Checker 给每篇作文评了3次，所以共有219个分数。

按题型和来源分开的结果，见 [`results/results.md`](results/results.md)。

## 自己核对

只需要 Python 3：

```bash
python3 scripts/compute_results.py
```

脚本会读取分数表，重新生成 `results/results.md`。

## 文件

| 文件 | 内容 |
| --- | --- |
| `data/ielts-writing-checker-accuracy-scores-2026-12-16.csv` | 分数表，每篇作文一行 |
| `scripts/compute_results.py` | 计算上面所有数字的脚本 |
| `results/results.md` | 脚本生成的结果 |

## 分数表的列

| 列 | 含义 |
| --- | --- |
| `id` | 序号，1到73 |
| `source` | 收录这篇作文和官方分数的出版物 |
| `where_to_find` | 作文在出版物中的位置 |
| `source_url` | 官方下载链接（有的话） |
| `module` | Academic 是A类，General Training 是G类 |
| `task` | Task 1 或 Task 2 |
| `official_score` | 官方公布的这篇作文的分数 |
| `ielts_writing_checker_1`、`_2`、`_3` | IELTS Writing Checker 的3次评分 |
| `chatgpt`、`engnovate`、`writing9` | 这三款工具各1次的评分 |
| `writing9_shown` | Writing9 网站上显示的分数 |

## 73篇作文的来源

| 来源 | 篇数 |
| --- | --- |
| IELTS官网评分样本 | 27 |
| Official IELTS Practice Materials 1和2 | 20 |
| 剑桥雅思18–20 | 26 |

作文版权属于原出版方，所以这里没有作文原文。你可以按 `source` 和 `where_to_find` 找到每一篇。

## 测试方法

- 四款工具拿到的题目和作文相同，都没有看到官方分数。
- A类 Task 1 的图表，会在工具支持图片时一起提交。Writing9 不支持图片。
- IELTS Writing Checker 和 ChatGPT 的分数来自2026年12月的测试，Engnovate 和 Writing9 的分数来自2026年7月。
- “ChatGPT”指2026年12月普通用户默认使用的快速回复版本。
- Engnovate 和 Writing9 的分数由我们按资料顺序手工记录。
- Writing9 最低显示“<4”，计算时按3.5分处理。

## 局限

- 新的评分方法，是在看过这73篇作文的测试结果之后确定的。因此，这里的数字可能比在新作文上的表现略好。
- 73篇的数量不多，工具之间的微小差距可能只是偶然。
- ChatGPT、Engnovate 和 Writing9 对每篇作文只评了1次，再评一次分数可能会变。
- 测试之后，这些工具可能已经更新。
- 四款工具给出的都是预估分数，不能当作雅思官方成绩。

## 更新记录

- **2026年12月：**第一版。以后的新测试会用新的日期文件，这份文件会一直保留。

## 使用许可

数据和说明文字按 [CC BY 4.0](LICENSE-DATA) 许可免费使用，请注明来自 IELTS Writing Checker，并附上[准确率研究](https://ieltswritingchecker.org/zh-CN/blog/ielts-writing-checker-accuracy-study)的链接。脚本按 [MIT 许可](LICENSE-CODE)使用。

发现错误？请写信到 info@ieltswritingchecker.org。
