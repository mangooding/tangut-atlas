# 西夏文造字谱

**万彬**　|　[阅读论文 PDF](paper/tangut.pdf) · [下载整个项目](https://github.com/mangooding/tangut-atlas/archive/refs/heads/main.zip) · [逐字候选](data/proposals.tsv) · [原录回验](data/control.tsv) · [数据说明](data/README.md)

西夏文的“浊”可以用“不”和“清”各取一件来解释。把《文海》明写的拆字说解遮去，单读释义，还能认出原来引用的两个字吗？

论文[《西夏文构形回推的证据与限度》](paper/tangut.pdf)以 90 条已有说解检验这一办法，另考察 409 个待考字。“浊”的解释已见龚煌城 1982 年论文第 174 页。值得追问的还有一个相反的例子，程序给“蜂”找到了另一个同样可以译成“虫”的字，字形和汉译都合，却引错了字。

## 再订稿 v1.2.0

[336 字逐字表](data/third.tsv) · [两字取件](data/joins.tsv) · [32 字考按](data/judgments.tsv) · [增省与换件](data/changes.tsv) · [声母族](data/series.tsv) · [实录反切](data/attested.tsv) · [附录三待考字](data/pending.tsv)

论文第十六至二十三节续考前次未能拼合的 336 字。下表按字头去重。能取两字的优先计入第一类，另有 12 字兼有换件等关系，未重复计数。

| 范围 | 两字取件假说 | 仅见换件、增省等 | 两类皆无 | 仍无两字式 |
| --- | ---: | ---: | ---: | ---: |
| 142 个疑难字 | 12 | 10 | 120 | 130 |
| 其余 194 字 | 20 | 26 | 148 | 174 |
| 合计 | 32 | 36 | 268 | 304 |

《同音》丁本 8B56 背隐的“子无”“子亡”可以解释两个称谓何以只换末件。𘍜 记“蹦”，若取 𘍚 和 𗪭 各两件，拟音也能相合。两字自有反切可查，合起来切“蹦”则是本文的推测。32 字中还包括有多种解法、只有间接词例或余音不尽合的例子，请连同考按引用。

首两件 𘠊𘡃 和 𘣘𘫿 分别见于 12、7 个有读字，声母各自相同。限于非 QY 字，前者只余 1 个有读字，后者有 3 个。另有 𘡊𘢉 四字同读 kh-，传本用 𗒯、𘊾 切 𗒮。卷末孤字 U+18D1A 也具此形，试拟 kh-，全音及词义未定。见[图版及前人异读](https://www.unicode.org/wg2/docs/n5217r2-Tangut-components-ideographs.pdf#page=42)。[基础例组](data/basis.tsv)扩为 19 项，分别标出表意、表音和共用构件，不能据此排定造字年代。

## 增订稿 v1.1.0

[385 字再考](data/recheck.tsv) · [表意、表音和构件例组](data/basis.tsv) · [四处字形校勘](data/variants.tsv) · [26 个韵表未收字](data/unplaced.tsv)

论文第 11 至 15 页及附录二增考原先未拼全的 385 字。原有 24 字仍在第一轮表中。下表两种新拼法没有重叠，同音参照及试拟声母不计入拼全。

| 范围 | 字数 | 按音形有解 | 同词取件有解 | 两法都未拼全 |
| --- | ---: | ---: | ---: | ---: |
| 缺可比的原切与释文 | 182 | 37 | 3 | 142 |
| 有原条，按原法未合 | 203 | 6 | 3 | 194 |
| 合计 | 385 | 43 | 6 | 336 |

- 在 182 字中，最整齐的一组是韵表标作 QY 的 29 字。参校魏安的 [N5206](https://www.unicode.org/wg2/docs/n5206-Tangut-glyph-correction.pdf#page=3) 后，22 字能拼合，16 字仅一解。以 𗄅 为例，末件由 𘣑 改作 𘡱，才合 𗡮 的读音。九个字都从 𗄐 取开头两件，后字恰均读 ś 声母。
- 组外另有 21 字符合机械条件，证据弱得多。其中 6 字有可比原切，未找回一对完整的上下字。请将[音形拼法](data/sound_pairs.tsv)和[传本反切](data/fanqie.tsv)分开引用。
- [同词取件](data/word_pairs.tsv)里，“削、宰割、砍切”三字共用的 𘫨 颇值得复查。试拟的声母是 𗄇 的 tś- 以及 𗷋、𗷒 的 t-。尚无材料给这三字定音，也不能把构件复用关系排成造字年表。

## 查一个字

下载压缩包并解压，双击根目录的 [index.html](index.html)。保留同目录下的 `assets`、`paper` 和 `data` 文件夹。查字不需要联网或安装软件。可输入西夏字或码位。可在“再考”中筛选缺原条的字，在“基础”中从一个代表字追查整个例组。“续考”可单列疑难组与附录三的 45 字，“声母族”可按首两件查看同族各字及后字歧义。

| 字 | 码位 | 看什么 |
| --- | --- | --- |
| 𘈶 | U+18236 | “子无”“子亡”对举，表 15 |
| 𗷈 底 | U+17DC8 | 两向反切，单向合形，表 18 |
| 𘍜 蹦 | U+1835C | 供字自有反切，表 19 |
| 𗄇 | U+17107 | 五种后字与失读字的声母，表 20 |
| 𗅿 浊 | U+1717F | “不”和“清”取件，论文图 1 |
| 𗾡 蜂 | U+17FA1 | 释文中另一“虫”字造成的别解，表 4 |
| 𘜊 抛 | U+1870A | 反切上下字与左右件，表 7 |
| 𗄅 筑 | U+17105 | 比较校前、校后，表 11、12 |
| 𗷒 | U+17DD2 | 由首段试拟声母，表 13 |
| 𘟟 砍切 | U+187DF | 两件分别见于 3 字和 431 字，表 14 |

浏览器随附 Noto Serif Tangut 字体。少数新补字在页面上以十六进制码位代示。GitHub 的在线文件预览不运行交互网页，也可能显示不全西夏字。

## 复核研究结论

用 Python 3.10 或更高版本，在本目录执行。主分析只用标准库。核验命令不改动数据。

```sh
python scripts/analyze.py
python scripts/fan.py
python scripts/extend.py
python scripts/revisit.py
```

- **全谱。** 在 6,177 个码位中，5,989 字进入结构比较。三种全形判据都保留且有同组、共反切根据的起点有五个。起点随判据改变，不能据此确定“最早五字”。
- **回验。** 90 条中，原录两字在释文俱见的有 15 条，能拼全的也有 15 条，两组重叠 12 条。10 条含原录组合，另有 5 条只得别解。详见论文表 3、表 5。
- **考察。** 150 字具有可检释文。原配有解 21 字，同卷 15,902 次错配仅 12 次有解。另有 3 个反切候选，共 24 字、36 个有序来源对、37 种分配。单独按来源对计，18 字只有一对。再分取件位置，只有一种分配的为 17 字。个别分配仍有首、末两处可取。
- **文献。** [《掌中珠》844 个位置](data/palm.tsv)记录各栏状态及异本参照。另有[合编例句位置](data/witness.tsv)可循书名与字位回查。合编本中文字段覆盖 6,086 字，其中含校记及多来源条目。

### 换用原始资料再算一次

以下第一条命令会联网下载 36 个来源文件到仓库外的目录并逐个核对 SHA-256。使用前请查阅[资料说明](NOTICE.md)。第二条只读已经备好的文件。两种方法任选其一。

```sh
python scripts/from_sources.py ../tangut-inputs --fetch
python scripts/from_sources.py ../tangut-inputs
```

程序重读魏安字形描述、补充区资料、两组拆字转录及 32 个合编例句分片，以公开表固定的 5,989 字和 409 字为抽样边界，重新生成释文检验并与 `heads`、`control`、`cuts`、`hits` 逐行核对。上游若更换内容，程序会指出指纹不符的文件。原始资料的版本、名称与下载位置见 [legacy/inputs.tsv](legacy/inputs.tsv)。另可独立校验反切用字、检字号与韵书行。

```sh
python scripts/fan.py ../tangut-inputs/TangutIDS.txt ../tangut-inputs/unicode.txt ../tangut-inputs/rhyme.csv
```

后两个文件按输入清单另备。增订稿另附独立复算程序。把下列五个源文件按指定短名放在同一个目录，脚本核对 SHA-256 后重建 9 张数表，逐行与公开版比较。手编的例组另作关系检查。

| 短名 | 所据文件 |
| --- | --- |
| TangutIDS.txt | [魏安字形表](https://babelstone.co.uk/Tangut/TangutIDS.txt) |
| sup.json.gz | [补充区拆分](https://github.com/mkpoli/tangut-input/blob/0d10b6020a7020000a53ee22b55c7eda646755f8/app/data/tangut-supplement.json.gz) |
| entries.json.gz | [拟音表](https://github.com/mkpoli/tangut-input/blob/0d10b6020a7020000a53ee22b55c7eda646755f8/app/data/tangut-entries.json.gz) |
| rhyme.csv | [韵书对照表](https://github.com/nkay0/Tangut-rhyme-dictionaries-data/blob/5feb1ef399041c2749a5c007f4850c6bd53a0c65/tangut%20rhyme%20dictionaries%20data.csv) |
| tin6.json | [词目所在文件](https://github.com/tinbreaker/tangutdata/blob/b97b82f2dd10a42776e3ae4e0b739a4e8e262d76/tangutdata.json) |

```sh
python scripts/extend.py --inputs ../tangut-inputs
```

再订稿复算在上述五个文件之外还需要前述 32 个合编例句分片，短名为 `tdo5-examples-00.json.gz` 至 `tdo5-examples-1f.json.gz`。运行 `python scripts/revisit.py --inputs ../tangut-inputs` 可从原料与前次冻结的考察组重建 15 张表，与仓库逐行比对。`judgments.tsv` 与 `basis.tsv` 另作键值和引用检查，考按本身须核原书。

用 `python scripts/viewer.py` 可从附表重建本地字谱。论文的[排版源文件](paper/tangut.html)采用 A4，按原大打印、关闭浏览器页眉页脚、启用背景图形。已排好的 PDF 嵌入字体，应以该文件核对版面与字形。

## 公开范围与引用

[历史程序](legacy/README.md)保存字形分析、文献配准、校读与旧版字谱的生成过程。含私人校读底稿、受限影印件、整部第三方转录和释义的本地合订网页不随库发布。部分早期人工底表只有字段说明及指纹，完整复刻旧网页仍需自备。公开版字谱、论文和上述主分析不依赖这些底表。

> 万彬，2026，《西夏文构形回推的证据与限度——以〈文海〉九十条拆字说解与四百零九个待考字为中心》，《西夏文造字谱》再订稿，v1.2.0。

[引用元数据](CITATION.cff) · [代码 MIT](LICENSE) · [论文、原创图表及研究编排 CC BY 4.0，第三方材料另见说明](NOTICE.md)

如有异读，请附字形、码位、版本、卷叶和行位。若主张改变一条取件关系，请同时标出原字保留了哪一部分。
