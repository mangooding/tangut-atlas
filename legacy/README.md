# 《西夏文造字谱》早期程序与校读记录

本目录收存从最初字形统计到 409 字复核的历次程序。旧版按研究进展逐次缩小核查范围，早期网页中的数字和判断保留了当时的口径。引用结论时，请核对本仓库的论文与附表。

## 先找哪一个文件

| 所查问题 | 程序或模板 |
| --- | --- |
| 两个“七”的字形、早期统计和图示 | `count.py`、`build.py`、`read.html`、`typeface.py`、`marked.py` |
| 怎样由字形描述得到整形包含、同音换件和候选起点 | `lineage.py`、`atlas.py`、`atlas.in` |
| 如何从 2,581 个未连线字中区分引文、形义相合与待查关系 | `bridge.py`、`supplement.py`、`integrate.py`、`reading.inc`、`extra.*` |
| 733 字复核、比对编码文献和书影 | `sieve.py`、`bookwork.py`、`compareplates.py`、`folio.py`、`reader.py`、`third.*` |
| 510 字的取件和反切检验、分栏初录及词义对照 | `parts4.py`、`hold4.py`、`fancut4.py`、`pre4.py`、`openings.py`、`groupscan4.py`、`glyph4.py`、`collate4.py`、`cross4.py`、`proof26.json`、`fourth.*` |
| 《掌中珠》的图文定位、异本补读和校记 | `match5.py`、`align5.py`、`edition5.py`、`fifth.reader`、`fifth.py` |
| 409 字逐字回查、同卷置换、90 字回测 | `infer5.py`、`evidence5.py`、`control5.py`、`fifth.*` |

文件均在 [src](src/) 中。`atlas-qa.cjs` 检查旧版页面、导出行数和小屏显示。其他 `.cjs` 文件和 `proof.html` 供早期查字、核图使用。运行这些脚本需要 Node.js、Playwright 和相应的 Chromium。

## 如何核对材料

[inputs.tsv](inputs.tsv) 逐件登记 138 份历史输入与中间文件的相对路径、字节数、SHA-256 和来源。各级按下表依次累加。原始网页、图像及数据集可能已有改动。以原样取回的文件核对字节，改过行尾或重新压缩的文件也会使校验失败。

| 参数 | 累计文件数 | 可以完成的工作 |
| --- | ---: | --- |
| `base` | 7 | 运行 `count.py` 和 `lineage.py` |
| `cross` | 12 | 加入 Unicode 来源表、拆字引文和词典索引，运行 `bridge.py` |
| `analysis` | 54 | 依据已保存的 510 字阶段快照和分栏资料，重算 409 字与 90 字回测 |
| `atlas` | 125 | 依据已保存的图像分析结果，生成旧版完整离线网页 |
| `regenerate` | 138 | 另含图像分析和分栏配准所需的原件，可逐项比对中间结果 |

清单中有 110 项列出上游地址。来自 [tangut-input](https://github.com/mkpoli/tangut-input/tree/0d10b6020a7020000a53ee22b55c7eda646755f8) 和 [TDO](https://github.com/wjhuah/tdo/tree/0f3c6d100f28de2c3651a473a64ddcf451052644) 的压缩文件、分栏表和字形字体，已对照对应提交中的 Git 对象逐件核过。请下载文件本身，按清单的 `name` 列存放。其余来源的用法如下。

* 魏安的 [Tangut IDS](https://babelstone.co.uk/Tangut/TangutIDS.txt) 和[简明英释](https://babelstone.co.uk/Tangut/XHZD_2008_Definitions.txt) 分别保存为 `TangutIDS.txt` 和 `xh.txt`。从 [nkay0 的韵书数据](https://github.com/nkay0/Tangut-rhyme-dictionaries-data) 取含两版《同音》和李范文编号的 CSV，保存为 `rhyme.csv`。上述资料以文件指纹识别历史版本。
* [国文学研究资料馆贻安堂本](https://doi.org/10.20730/100354804)按 IIIF 清单顺序保存 46 幅宽 2,150 像素的图像，文件名从 `zzz/00000.jpg` 起算。图号等于文件数字加一。馆方所列 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) 限制仍适用。
* [TangutOCR-Bench](https://huggingface.co/datasets/FlagRain/TangutOCR-Bench/tree/fe7c0abadff5d96b3b6c6935a45b623a6e894510) 的四个 Parquet 文件保留原始分栏。取 `id, page, folio, role, text` 五列，按 `id` 排序。四表分别有 16、2,898、4,053、1,085 行。分栏、词条、字数三者不能互换。
* 四项 `extract` 指 PDF 的逐页文字数组，第一项为第 1 页。`n4522t.json` 保留原制表符。不同工具输出的空白和字形映射可能不同，故原始 PDF 和文字缓存分列。
* 十七项 `derived` 标明生成程序。七项 `local` 为早期工作底稿，包括汉词与汉字注音分栏稿、词目次序表、四份依词序汉译的短释以及 510 字手校表。核对这些表格可参看 `openings.py`、`cross4.py` 和 `fourth.py`。它们不能只靠下载上游文件恢复。

目录中没有附带整部词典、转写底稿、书影、字体或第三方程序。完整还原旧版网页需要自备清单中的底稿。原始材料各按其来源授权使用，公开本项目程序不改变原件的许可范围。

## 离线检查与工作副本

使用 Python 3.11 或更高版本，从本目录执行。第一个命令仅校验。第二个命令在仓库外新建工作目录，将源码和核验通过的输入放到同一个 `.tangut` 子目录，不改动输入目录。以下路径均为示例。

```sh
python prepare.py ../../inputs --stage base
python prepare.py ../../inputs --stage base --out ../../study-base
cd ../../study-base/.tangut
python lineage.py
```

如有整套缓存，另用 `--stage atlas --out ../../study-atlas` 建立副本，进入该副本的 `.tangut` 子目录，执行下列命令。旧版输出会内嵌图版和词典字段，应留在本地使用。

```sh
python rebuild.py snapshot
python evidence5.py
python control5.py
python atlas.py
```

`snapshot` 从前四阶段重建 `d5.json`，已有文件按解析后的数据比对。该快照中状态值为 6 的 409 字构成本轮的待查组。回测另外抽取 90 字，直接读取 `bridge.forms`，无需先生成网页。两项分析重写工作副本内的 `evidence5.json` 和 `ctrl5.json`。旧版完整页面生成在工作副本上一级。

若要重查图像配准，可在 `regenerate` 副本中先执行 `python rebuild.py columns`，再执行 `python match5.py`。前者用 DuckDB 重取分栏，后者用 OpenCV 与 NumPy 重新匹配书影。更早的书影测量程序依次为 `folio.py`、`reader.py`、`pre4.py`、`openings.py`、`groupscan4.py` 和 `glyph4.py`，还需 Pillow。`compareplates.py` 另用 pypdfium2 定位 N5031 表内的图片。字体栅格化、PDF 提取方式和数值库差异会影响比形分值。旧程序 `cross4.han` 在 Windows 上调用系统繁简转换，其他平台保留原字，涉及汉字相同词项的筛选可能有别。

整理时删去了浏览器的本机路径，分离了分栏配准与前四阶段快照的入口，并将回测改为直接取同一份拆字表。已核对四份分栏的每一行、前四阶段快照的数据对象和 90 条回测结果，均与留存数据一致。
