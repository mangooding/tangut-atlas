# 署名、许可与所据版本

《西夏文造字谱》及论文的作者为万彬。程序中用于分析或显示的第三方材料各依其原有条款。项目不对公共领域古籍、字形码位、他人转录或客观事实本身主张排他权利。

- 自编程序及页面模板按 [MIT](LICENSE) 开源。论文、原创图表、考释文字以及有独创性的研究数据编排按 [署名 4.0 国际（CC BY 4.0）](https://creativecommons.org/licenses/by/4.0/deed.zh-hans) 许可。再用时请标明万彬、作品名、版本、仓库链接和所作改动。引用文献和他人作品仍须另行标明原出处。
- [Noto Serif Tangut](https://github.com/google/fonts/tree/main/ofl/notoseriftangut) 按 [SIL OFL 1.1](assets/OFL.txt) 原样随附。Unicode 字符属性遵循 [Unicode License v3](assets/UNICODE-LICENSE.txt)。字形的分列、压缩和显示是研究中的具体选择。
- 字形参照 [Andrew West 的 Tangut IDS](https://babelstone.co.uk/Tangut/TangutIDS.txt)、[字头表](https://www.babelstone.co.uk/Tangut/WenhaiUnicode.html)、[拆字专题](https://www.babelstone.co.uk/Blog/2010/04/untangling-web-of-characters.html) 及 [mkpoli 的西夏文输入项目](https://github.com/mkpoli/tangut-input/tree/0d10b6020a7020000a53ee22b55c7eda646755f8)。音类、反切及字位参照 [nkay0 的韵书数据](https://github.com/nkay0/Tangut-rhyme-dictionaries-data)。本仓库给出考察字涉及的对照、编码位置和统计关系。未收原站整表。
- 例句位置及释义覆盖状态据 [Tangut Dictionary Online](https://github.com/wjhuah/tdo/tree/0f3c6d100f28de2c3651a473a64ddcf451052644)，其中有 [MiCA](https://github.com/wjhuah/MiCA)、[Open Tangut](https://github.com/imlooh/open-tangut) 和[古今文字集成](https://www.ccamc.co/tangut_intro.php) 的材料。合编不使多次转录的同一出处成为多份独立证据。公开字谱不含整部词典和例句正文。
- 《番汉合时掌中珠》据清光山西厳寺、国文学研究资料馆所藏[贻安堂本，DOI 10.20730/100354804](https://doi.org/10.20730/100354804)，原书影采用 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)。校录参考 [FlagRain 的 TangutOCR-Bench](https://huggingface.co/datasets/FlagRain/TangutOCR-Bench/tree/fe7c0abadff5d96b3b6c6935a45b623a6e894510) 和 [mkpoli 试读](https://github.com/mkpoli/tangut-input/tree/62220c2b2816d796bfdafc94b9c02b39b326d2a4/data/readings/cells)。有关图像数据含研究用途限制。论文表 8 按四栏关系重排三例，供学术讨论。公开附表仅列编号、对照关系、校勘状态和出现位置，不分发书影、现代影印页、整部转录或其打包网页。
- 论文与程序所据版本详见[输入清单](legacy/inputs.tsv)与论文末页。资料受原始许可或使用条件约束的部分，不因与自编代码同列而改用 MIT 或 CC BY。

## 增订稿所据材料

- 同词取件据 [tinbreaker 的 tangutdata](https://github.com/tinbreaker/tangutdata/tree/b97b82f2dd10a42776e3ae4e0b739a4e8e262d76) 的词目次序。使用时请保留原数据出处。仓库只列与这项分析有关的编号、关系和统计，不转载整个词表或释义。原文件 tangutdata.json 的 SHA-256 为 `573bd4b7075b0a053e300c18e8f75d04a4b3f997ea5c46c2e6e0e4d422f6aa6d`。
- 校字所据为 Andrew West 2023 年的 [WG2 N5206](https://www.unicode.org/wg2/docs/n5206-Tangut-glyph-correction.pdf) 和 Andrew West、Viacheslav Zaytsev 2025 年的 [WG2 N5303](https://www.unicode.org/wg2/docs/n5303-additionalTangut.pdf)。另参照 [WG2 N4522](https://www.unicode.org/wg2/docs/n4522.pdf) 与[韵书对照表](https://github.com/nkay0/Tangut-rhyme-dictionaries-data/tree/5feb1ef399041c2749a5c007f4850c6bd53a0c65)。页面字体、字形拆分和写本可能互有出入。四项校记仅在本次再考中使用，原始字形表与第一版的分析没有随之改动。

## 再订稿所据材料

- 《同音》背隐、《文海宝韵》及《圣立义海》等定位沿用上列合编转录的书类和字位。只发布研究所需的定位、取件和统计。双字词序沿用增订稿，`joins.tsv` 与 `changes.tsv` 的数字可按相同版本复检。
- U+18D1A 对读 Andrew West, [Proposal to Encode 2 Tangut Components and 28 Tangut Ideographs](https://www.unicode.org/L2/L2023/23246-wg2-n5217r2.pdf#page=42), JTC1/SC2/WG2 N5217R, 2023-10-02, §4.26, Fig. 37。俄罗斯科学院东方文献研究所藏 Tang. 35/1，叶 31B。聂鸿音的录字据该页转引。试拟 kh- 出自本次构件比较。库内不附影印页。
- 本版新增手编考按与构件分组。常用汉译为检索方便而简写，待核义与不同训释均须回查原条。公开的材料以及所附许可不延及来源站点的整部字典。

## 三订稿所据材料

- 本轮用 [N4522 页 351–352](https://www.unicode.org/wg2/docs/n4522.pdf#page=351) 参校两形的检字号，编码提案的旧位置与现行码位分列。来源号按输入清单中 TangutSources 的 kTGT_MergedSrc 字段。
- 省中一件的对照见 Andrew West，[N5217R 页 38–39](https://www.unicode.org/L2/L2023/23246-wg2-n5217r2.pdf#page=38)，图 33、34。U+18D16 的读法为魏安所拟，未作为传本原切。U+18D17 与 U+17D92 须分别查验。
- 李栏、龚栏均指 [tangut-input 固定版本](https://github.com/mkpoli/tangut-input/tree/0d10b6020a7020000a53ee22b55c7eda646755f8/app/data) 中的字段。两栏共享韵表，不能作两个独立版本。<img src="assets/type/17FDA.png" width="29" height="28" align="absmiddle" alt="U+17FDA"> 另参词目文件 GHC 栏，异读照存。合编转录《德行集》#10 按单元号核对，未以此宣称亲校写本。举例、译音和出处仍须按所引版本复核。

## 四订稿所据材料

- 切语的“明载”“承自”取自 Mathieu Beaudouin, [The Digital Wenhai 1.2](https://doi.org/10.5281/zenodo.23956653)，经输入清单的 `wenhai.json.gz` 使用。甲、乙切表示《合编》转录的先后两栏，功能参照[韩小忙主持项目成果简介](https://www.nopss.gov.cn/GB/219506/219508/219527/14640253.html)的“注音”条。
- [N4522 原表](https://www.unicode.org/wg2/docs/n4522.pdf)的旧拟位、笔码只列核对需要的单字资料。N5217R 图 21、24 见[编码提案第 26 页](https://www.unicode.org/L2/L2023/23246-wg2-n5217r2.pdf#page=26)及第 29 页。U+18D0C、U+18D0F 超出随附字体覆盖范围，在论文以码位和构件序指代。
- 读音字段见既有固定版本 `entries.json.gz`。索氏栏是[维基词典相应转录栏](https://en.wiktionary.org/wiki/Module:txg/data/Sofronov1968)的转录资料，未校索氏原书。另核 [Miyake 数据表](https://www.amritas.com/Tangut/tangutdb-1-0.pdf#page=166)和[《同音》图版检索](https://www.babelstone.co.uk/Tangut/TongyinLookup.html)。字表重复采用某一读法不能计为多份原始证据。
- 《大悲陀罗尼》例据[梵夏对读本](https://wikisource.org/w/index.php?oldid=909689)，所据录文有拟补。引例只用于核实记音用法。其他例证的字头、词序、字书条号均按原有清单定位。

## 五订稿

- 单字条校勘参 [West、Zaytsev 2025，N5305](https://www.unicode.org/wg2/docs/n5305-TangutGlyphChanges.pdf)，页 95、134、144。U+185B2 异写关系据前人，倒取双字词的解释为本项目试案。《番汉合时掌中珠》甲本 13.4B、《杂字》乙本和韩氏注据提案转引。未据此声称已完成《掌中珠》全文校录。
- 旧拟位、检字号与笔码参 [N4522](https://www.unicode.org/wg2/docs/n4522.pdf)、[N5134](https://www.unicode.org/wg2/docs/n5134-Tangut-corrections.pdf) 以及魏安[《文海研究》检字索引](https://www.babelstone.co.uk/Tangut/WHYJ_Index.html)。同音条次与韵位的不同编号须逐项对应。
- [32 张构件示意](assets/diagrams)取随附 Noto Serif Tangut 的构件轮廓，Copyright 2022 The Noto Project Authors，随附 [SIL OFL 1.1](assets/OFL.txt)。依结构式独立排布，供查检布局，不能用于核定笔形或代替字书原图。行内字样与构件示意可用 `python scripts/readme.py --write` 和 `python scripts/diagrams.py --write` 重建。

## 六订稿

- 影录合编据[清光山西厳寺藏本，国文学研究资料馆](https://doi.org/10.20730/100354804)，图像依 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)，作等比缩放、框选与局部展示。参用 [FlagRain 分栏及选页](https://huggingface.co/datasets/FlagRain/TangutOCR-Bench/tree/fe7c0abadff5d96b3b6c6935a45b623a6e894510)。分栏数据集标明研究用途。所据《俄藏黑水城文献》第十册与《番汉合时掌中珠整理与研究》的影印和排印内容均留在外部。请依各来源的使用条件自行取得材料。公开仓库含定位、订读、简短引例、录入和编排程序。研究用影录本不适用项目的开源许可。
- 异写参 [Andrew West, Tangut Variants](https://www.babelstone.co.uk/Fonts/Tangut_Variants.html)，例如 F0568、F0289 及 F045F。卷中轮图另参 [West 2006，Mani Stones in Many Scripts](https://www.babelstone.co.uk/Blog/2006/11/mani-stones-in-many-scripts.html) 所引铜镜摹文。各类来源与字形判定见论文第五十三至六十五节。旧版分母校正见第四十四节。

## 七订稿

- 张光伟，[《西夏文字典〈文海〉的网络分析》](https://achieve.dhcn.cn/site/works/dhjournal/202201/20374.html)，《数字人文》2022 年第 1 期。本文借鉴有关循环解释和定义距离的讨论。四百零九字的依赖表由本项目各轮试案合并，允许一字有多种取法。
- 凉州碑纪年参[中央美术学院拓片著录](https://dlibgate.cafa.edu.cn/rubbing/item/4946--?offset=6)及[维基文库西夏文录文](https://wikisource.org/wiki/%F0%97%B4%82%F0%97%B9%AD%F0%97%82%A7%F0%98%9C%B6%F0%98%8D%9E%F0%97%83%9B%F0%97%89%94%F0%97%BF%A3%F0%97%BF%B7%F0%97%BD%94%F0%98%97%A3%F0%97%97%99%F0%98%90%86%F0%98%9D%9E)。核字使用 [mkpoli 的录例文件](https://github.com/mkpoli/tangut-input/blob/0d10b6020a7020000a53ee22b55c7eda646755f8/app/data/tangut-attestation.json.gz)，号依录文分段。附表列编码及位置，未重刊录本。碑与《掌中珠》用字的历时比较不能替代逐行拓片校勘。
- 四栏、词目、笔码、文例与异形使用上述各版的材料。异体查 [West 的异写表](https://www.babelstone.co.uk/Fonts/Tangut_Variants.html)，例如 F0040、F063C、F15EC。原录与编者取舍见附表及论文第六十六至八十节。所有“首次”“仅见”均以实际检索的材料为限。

## 八订稿

- 孙伯君，2008，《[〈吉祥遍至口合本续〉中的梵文陀罗尼复原及其西夏字标音](https://www.sinoss.net/uploadfile/2010/1130/10550.pdf#page=3)》，《西夏学》第三辑，第 30 页。该文讨论小字标长。本文据所示字形比对 Unicode 字头，字内部件的比较为本研究试说。
- [《大悲陀罗尼》梵夏对读本](https://wikisource.org/w/index.php?oldid=909689)依该版段氏对读文字，区别拟补、正文及注记。逐行表只列次数和相邻字定位。对文所列梵语为参照，未认作所据的确切梵本。
- 继续采用既列版本的 Unicode、N4522、West 异写表、音韵资料、古今文字集成索引、TDO5 引例、词表及碑录。《掌中珠》依合编位号，校薄荷、葱、蒜、韮见 19.2.2、19.5.4、19.5.5、19.6.1 和俄影第 33 图。原影与第三方合订全文不随库转载。研究者可据各表的版次、字位、行次和用字回查。

## 九订稿

- 瓜州监军司司名与二年残款据 Andrew West [2020 年 10 月 31 日第 6 则起的释读](https://www.babelstone.co.uk/Twitter/Archive_2020.html#Status_1322560372826669062)与[第 7 则所在的同日记录](https://www.babelstone.co.uk/Twitter/Archive_2020.html#Status_1322562409702240256)。按傅斯年图书馆藏片释文取 5 字、7 字。方括号内的拟补不计。未据该藏原件重新释草。国家图书馆[《第四批珍贵古籍名录专辑》印页 31](https://www.nlc.cn/migrated/www.nlc.cn/newhxjy/wjsy/wjls/wjqcsy/wjd44q/201401/P020140108539744419669.pdf#page=4)第 11233 号为另一藏件，元年款只供参校。
- 拜寺沟墨书木牌据 [West 图集 F065](https://babelstone.co.uk/Tangut/BaisigouFangta.html#F065)所列开工日期，十二个字位中“三”重出。凉州碑和《掌中珠》沿用上版录文及定位。取样有别，不能以未见断定某字后造。
- 索引依 [West 校录李范文 1997 年本](https://www.babelstone.co.uk/Tangut/XHZD_Index.html)。另查 [N4522](https://www.unicode.org/wg2/docs/n4522.pdf) 第 378、486、510、515 页。异写、字头、词序、四栏拟音、反切、构件序、笔码及刻本引例沿用前述资料。数词另参[龚勋拟音表](https://homepage.univie.ac.at/xun.gong/tangut/phonology-202409.html)。本轮新增的取件案、对照条件和先后推论由本文负责。

## 十订稿

- 瓜州司名仍从 [Andrew West 2020 年 10 月 31 日第 6 则](https://www.babelstone.co.uk/Twitter/Archive_2020.html#Status_1322560372826669062)。第 7 至 11 则与王惠民[《西夏文草书〈瓜州审案记录〉叙录》](https://m.fx361.com/news/2018/1101/15491605.html)参读。各家换算有别，本文只用其相对次序。以《律令》五处六见及《亥年新法》一处一见的官称提出另一读法。这七例是官称三字的用例，不是七份瓜州残片。未经原片笔迹核定，两读并存。
- 校笔码参 [WG2 N4522](https://www.unicode.org/wg2/docs/n4522.pdf#page=458) 第 133、458、459 页等。拟编位置依提案本身，字典号与今码另存。异写参 West [Tangut Character Variants](https://www.babelstone.co.uk/Fonts/Tangut_Variants.html)，其中 F1537 是私用编号。反切、释语、词例、拟音与字形资料沿用前列版本。关于“幸”的连文取形为本文所试。
- 英藏夏藏对音写本据 West [索引](https://www.babelstone.co.uk/Tangut/TangutTibetan.html)及分号转录，分别为 Or.12380/[1842](https://www.babelstone.co.uk/Tangut/Or_12380_1842.html)、[3495](https://www.babelstone.co.uk/Tangut/Or_12380_3495.html)、[3909](https://www.babelstone.co.uk/Tangut/Or_12380_3909.html)、[3910](https://www.babelstone.co.uk/Tangut/Or_12380_3910.html)、[3911](https://www.babelstone.co.uk/Tangut/Or_12380_3911.html)。行位依网页，残损、异读和转写符号请回查原表。3910 与 3911 或属同一抄本。另据[草书字例](https://www.babelstone.co.uk/Tangut/CursiveExamples.html)及[拜寺沟方塔 F027](https://www.babelstone.co.uk/Tangut/BaisigouFangta.html#F027)尾行。仅给字位索引及对勘结果，未收原图。这些写本不列入四组纪年先后。

## 十一订稿

- 依 Andrew West [Examples of Tangut Huaya](https://www.babelstone.co.uk/Tangut/Huaya.html) 整理位置。瓜州增取 [Academia Sinica 188119](https://www.babelstone.co.uk/Tangut/Huaya.html#Academia_Sinica_188119) 押上两字。所取为押上文字，不据花押拟字。另参 [英藏 Or.12380/2349](https://www.babelstone.co.uk/Tangut/Huaya.html#Or_12380_2349) 的印、写年款，[俄藏 5949-29](https://www.babelstone.co.uk/Tangut/Huaya.html#IOM_5949_29) 及 [4597](https://www.babelstone.co.uk/Tangut/Huaya.html#IOM_4597) 的契尾署名与署职，[武威 G31·003](https://www.babelstone.co.uk/Tangut/Huaya.html#G31_003) 契尾和[国图 B11·023](https://www.babelstone.co.uk/Tangut/Huaya.html#B11_023) 写经末行。均据网页所释，未据原件重新释草。按[国家图书馆所述序年](https://www.nlc.cn/pcab/zy/pxjz/20181120_173931.shtml)暂置《掌中珠》于 1190 年，不由序年断定每词初见。
- 字形参 [West 异写表](https://www.babelstone.co.uk/Fonts/Tangut_Variants.html)。F05DB 所指为国图 B11·052《过去庄严劫千佛名经》57-46 的另一字，供省笔类比。F1537 据《夏汉字典》2008 年本第 1334 号。Or.12380/1843 (N)《杂字》12B4.03 与聂氏字形亦据该表定位。F 编号是该表私用编号。
- [WG2 N4522](https://www.unicode.org/wg2/docs/n4522.pdf) 对照按拟编位置与李号分列，参第 28、56、252、379、402、423、533、612、685 页等。提案拟位和现码不得直接对接。公开表只列校核结果。词例、碑段、切语与拟音沿用前述各版数据。还形、合禁及对照试验均由本文另作。

## 十二订稿补记

- 刘永增，[《敦煌“西夏石窟”的年代问题》](https://www.dpm.org.cn/Uploads/File/2020/04/07/u5e8bf25fd6df0.pdf#page=10)，《故宫博物院院刊》2020 年第 3 期，第 13–14 页、图十。第 65 窟只取图十局部试读，以原文所述校年为假设。未收入图版。
- 孙伯君，[《西夏文〈妙法莲华心经〉考释》](https://www.sinoss.net/uploadfile/2012/0620/20120620033238390.pdf)，俄藏 Инв. №4072、天理 26-16、英藏 No.3862。魏安，[Tangut Discoveries at the Shanzuigou Caves](https://www.babelstone.co.uk/Blog/2020/07/shanzuigou.html)，C.1，K2:197，《万病散》。检索文本据 [tinbreaker/tangut-text 固定版本](https://github.com/tinbreaker/tangut-text/tree/820fe592c8c0b1512867c70e5c84395a042667f3)，文件名和规范化散列见 [witness13](data/witness13.tsv)。只发布字位和比对统计，不附转录全文。
- “幸”的对译、异形与汉字音义参 [rare13_sources](data/rare13_sources.tsv) 所列魏安索引及字形表、《御定音韵阐微》卷十、《释名》卷五、WG2 N5217R2。古今文字集成与历轮字、词、例证库沿用旧版。各资料的权利归原权利人，仓库的许可范围不因索引或引用而变更。

## 十三订稿补记

- 魏安编 [1997 年《夏汉字典》部首索引](https://www.babelstone.co.uk/Tangut/XHZD_Index.html)、[西夏文异写表](https://babelstone.co.uk/Fonts/Tangut_Variants.html)。据 [rare14_luck](data/rare14_luck.tsv) 所列资料核对“幸”的音栏、英文索引、异写及条目定位。核到转录或索引的地方均未当作已见原书。两文件在原输入目录沿用 `few11xh.html`、`few11var.html`。
- 魏安编俄藏佛典目录提纲，[1963 年本](https://www.babelstone.co.uk/Tangut/1963_Catalog.html#No_315) 与 [1999 年本](https://www.babelstone.co.uk/Tangut/1999_Catalog.html#Tang_315)。原始 HTML 分别存作 `IOM14old.html`、`IOM14.html`，两份原始数据的 SHA-256 见 [catalog14.py](scripts/catalog14.py)。只按带写本标记的目录题名定位，不以书目题名代替写本原叶。
- V. Zaytsev、A. West，[Preliminary study of a manuscript fragment in an unidentified script from the Western Xia Shānzuǐgōu site，第 347 页注 7](https://www.babelstone.co.uk/Publications/Sofronov_2024_Zaytsev_West.pdf#page=6)，参 [Unicode L2/25-143 第 10 页](https://www.unicode.org/L2/L2025/25143-tangut-glyph-changes.pdf#page=10)。俄藏《同义》甲本 Tang. 24/1，旧号 2539，第 32B4 行，取题记纪年十三字。Andrew West，[Grains of Gold](https://babelstone.co.uk/Blog/2015/05/grains-of-gold.html)，取俄藏《碎金》741 号抄者署名五字。上述比对据已刊录文，未重刊影本。
- 字书、词例、四家拟音、古今文字集成、异体、笔序与《掌中珠》均沿用前版。新增的取件假说、声韵分组与次序试验由本文负责。未附第三方原始字库或目录全文。

## 十四订稿补记

- 按 [Unicode WG2 N4522](https://www.unicode.org/wg2/docs/n4522.pdf) 核天窗两写及相关字的笔序，详 [rare15_window](data/rare15_window.tsv)、[lex15_codes](data/lex15_codes.tsv)。提案拟位只用于查页，现行码位依字头取。对照时沿用前版古今文字集成、异体记录、词表、反切、四栏拟音与《掌中珠》校表。
- 韩小忙《西夏文词典》世俗文献部分第八卷（2021），第 1 页，[文字预览](https://dokumen.pub/8-l-5467251.html)，检索 L.1334。预览混栏。按引文在《文海》的位置核对反切，未据识别结果转录西夏字或校定原版字句。汉文句位和限制见 [rare15_luck](data/rare15_luck.tsv)。
- Andrew West，[Golden Guide](https://www.babelstone.co.uk/Tangut/Golden-Guide.html)、[Grains of Gold](https://babelstone.co.uk/Blog/2015/05/grains-of-gold.html)、[2019 年所录印背](https://www.babelstone.co.uk/Twitter/Archive_2019.html#Status_1173234756781318144)，依次存作 gold15.html、hand15.html、seal15.html。第三项只用年款入纪年试验。元德二年一印原释疑伪，未用。
- [tinbreaker/tangut-text 固定版本](https://github.com/tinbreaker/tangut-text/tree/820fe592c8c0b1512867c70e5c84395a042667f3)《新集碎金置掌文》《佛为海龙王说法印经》两份录文，依次取原始文本为 ms15_1.txt、ms15_2.txt。参 [Andrew West 经文目录与录文](https://www.babelstone.co.uk/Tangut/DragonKing.html)。整理本重复收录同一材料不增加独立见证。所用文本及网页散列列在 [hand15_sources](data/hand15_sources.tsv)，按 UTF-8 去开头 BOM，换行统一为 LF，去首尾空白，取 SHA-256。网页如经更新，须对照所用版本。仓库不附第三方全文。

## 十五订稿补记

- 关于独立成字的形、形符、声符和衍生关系，参龚煌城，[《西夏文的意符与声符及其衍生过程》](https://www1.ihp.sinica.edu.tw/Publications/Bulletin/161/Article/722)，1985 年，719–758 页。按前版合编、韵表、古今文字集成、掌中珠与综合录文取例。幸字参韩小忙词典第八卷第 1 页文字预览，详上版说明。原版页面尚未核验，推音试验仅用于排查。
- [《新集锦合辞》合校录文](https://wikisource.org/w/index.php?oldid=1021341) 取固定修订为 hand16pro.html。俄藏唐 35/1，旧号 765，另参英藏 Or.12380/1841。正文以 364 联为单位，合校补字不径系于刊年。原文未随项目重刊。
- Andrew West，[山嘴沟材料及《缘起》偈对读](https://www.babelstone.co.uk/Blog/2020/07/shanzuigou.html) 表一、表二存源网页为 hand16shan.html。[山嘴沟清单释读](https://www.babelstone.co.uk/Bluesky/Tangut.html#Post_3lcvnccw5ss2i) 存网页为 hand16blue.html。依录文核查，无意替代原件的古文字学鉴定。
- 新增的三个文件按 [hand16.py](scripts/hand16.py) 中 load 函数选择文字，各段以 LF 相接，不留尾换行。取 UTF-8 后的 SHA-256，详 [hand16_sources.tsv](data/hand16_sources.tsv)。附表提供字位、比对数据与必要短例。文字、网页、字典及原图的权利归各自权利人。

## 十六订稿补记

- 沿用此前的 Unicode、字典释义、韵表、词例及原文位置。分层取形和异写比较据 Andrew West 的 [Tangut IDS](https://www.babelstone.co.uk/Tangut/TangutIDS.txt) 与 [Tangut Character Variants](https://www.babelstone.co.uk/Fonts/Tangut_Variants.html)。笔数边界和末尾追加各件依 [Unicode 18 NamesList](https://www.unicode.org/Public/18.0.0/ucd/NamesList.txt) 的 U+18800 至 U+18AFF，笔序参 [WG2 N4522](https://www.unicode.org/wg2/docs/n4522.pdf)。旧拟编位置与今码分列。构件拆法、位置约束和依赖试验由本文提出。
- 俄藏黑水城刻本 IOM Tang.25，Inv. No. 121，第三颂《月月乐诗》。用[固定修订录文](https://wikisource.org/w/index.php?oldid=1186555)，文件 hand17o3.html。依起首四句、十二月甲乙两式取正文二十八段，另取尾款。参西田龍雄《西夏語「月々楽詩」の研究》，京都大学文学部紀要 25，1986 年，以及 Andrew West，[The Ode on Monthly Pleasures](https://www.babelstone.co.uk/Publications/The_Ode_on_Monthly_Pleasures_SOAS_2013.pdf#page=6)，2013 年讲稿第 2、3、6、10 页。刻款读作乾祐十六年四月。尾题行与款首重出的首字仅计一次。
- 英藏黑水城半草书残卷 Or.12380/226，K.K.II.0284.l，采用 Andrew West [The Hundred Dharmas of the Mahayana](https://www.babelstone.co.uk/Blog/2015/04/hundred-dharmas-of-mahayana.html) 的录文，文件 hand17bl4.html。首表以表头作第 0 行，取第 81 至 107 行首栏，保留两处空行。此件无可靠年款。研究据录文和已刊图版，未亲验实物。
- 两网页按 [hand17.py](scripts/hand17.py) 所列段落取 UTF-8 文本，LF 相接，不附尾换行，核对 [SHA-256](data/hand17_sources.tsv)。只发布核对结果、字位和必要的短例。第三方辞书、字形、转录、原图及底本的权利归各自权利人。

### 论文导出

论文的 HTML 和随库字体是排印底稿。用 Chromium 依 CSS 纸张尺寸打印，保留背景，关闭浏览器页眉页脚。若需复核本版 PDF，可安装 pypdf 后运行 `python scripts/pdf17.py print.pdf checked.pdf`，两个路径须不同。脚本仅在西夏字体的两字连续映射跨越 UTF-16 低代理项末端时拆分映射，修复本版 U+17400 的复制与检索，并按页核对字形所对应的码位。

## 十七订稿补记

- 按 Andrew West, [An introduction to the Tangut Homonyms](https://www.babelstone.co.uk/Publications/JCWS_2018_3.pdf), Journal of Chinese Writing Systems 2(3), 2018, pp. 198–199 表二与 [WG2 N4957 表一](https://www.unicode.org/wg2/docs/n4957-TangutComponents.pdf)核对《择要常传同名杂字》第四、五叶。两者同据一书，合为一证。230 目包括头、左、中、右、整字为旁以及末附四件。西夏文原书没有逐一指示创字来源。年代讨论见 West 2018, p. 196。字头 0556 与 1334 另核 [Radical Index to Li Fanwen’s Tangut Dictionary，第 157 面](https://www.babelstone.co.uk/Tangut/XHZD_Index.pdf#page=157)，仅据书号查音栏。
- 俄藏唐 22／1 末叶据 Andrew West, [One to Ten in Tangut and Flute](https://www.babelstone.co.uk/Blog/2012/12/one-to-ten-in-tangut-and-flute.html)。1173 年只系第 39a 叶年款首五字，谱侧十格另列，不据此给全书定年。
- 异写据魏安 [Tangut Character Variants](https://www.babelstone.co.uk/Fonts/Tangut_Variants.html)。F0556 所引英藏 Or.12380/3875 的写本背景参崔紅芬著、松森秀幸訳 [イギリス所蔵の西夏語『佛頂心大陀羅尼経』の翻訳・解釈と関連する諸問題](https://toyo.repo.nii.ac.jp/record/12987/files/higashiasiabukkyou8_211-265.pdf#page=8)，页 217–218。本文未将该异写系于特定写手。F04DA、F04FA 的 Homonyms 位置与《同音》新旧索引须分开。
- 字头、声韵及汉释检字沿用前述 tinbreaker 数据，取原始条目中与论证有关的字位、释义片段及本文统计。词序、各切字、《和坛记》分格等沿用原项目。字形对照继续用 [N4522](https://www.unicode.org/wg2/docs/n4522.pdf) 及 Unicode 字表，分辨拟编位与今码。未将第三方原件、整书转录或本地资料缓存纳入项目许可。

## 十八订稿补记

- 第 211 至 225 页所引词号、字书编号、夏汉平行语料行号及四栏拟音沿用前述资料。《类林》卷九 6A5、《同音》丁本 11A43、24B76 背隐与《文海宝韵》刻本卷一 7A61b 据相应转录核对。所列切语和词义须区分字书、自拟拼合与现代词表汉释。分形据魏安构件序、[N4522](https://www.unicode.org/wg2/docs/n4522.pdf) 与 [N5134 第 22 页](https://www.unicode.org/wg2/docs/n5134-Tangut-corrections.pdf#page=22)。<img src="assets/type/184E7.png" width="29" height="28" align="absmiddle" alt="U+184E7"> 的今码是 U+184E7。
- 大安宝钱据 Andrew West, [Tangut Coins](https://www.babelstone.co.uk/Blog/2007/01/tangut-coins.html)，仅从年号定范围。正德三年首领印据其[吉美博物馆印背录文](https://www.babelstone.co.uk/Twitter/Archive_2020.html#Status_1262822773770117121)。钱与印列作纪年旁证，与纸本分记。
- 俄藏 5949-29 内文姓名据 [Andrew West, Tangut Huaya](https://www.babelstone.co.uk/Tangut/Huaya.html#IOM_5949_29)。参校史金波[《黑水城出土西夏文卖人口契研究》](https://xbbjb.ucass.edu.cn/__local/0/95/8C/F51FE0BE342023A060035AAEF20_AFB484EE_1AC283.pdf#page=4)，2014，页 122、124、127。甲辰与纪年相违，分别试排。另参彭向前、李晓玉[黑水城夏汉合璧历日考证](https://www.sinoss.net/uploadfile/2010/1130/10734.pdf#page=3)，2009，页 52–56，不据旧拟年份收入早期字例。
- 所列文件散列供复核本次取段。书影、外部字典、全文转录及本地缓存不随本版分发。仓库许可不延及第三方原件。

## 十九订稿补记

- 词号、夏汉平行转录、字书定位与四栏拟音沿用前述材料。分形核 Andrew West [Tangut Variants](https://www.babelstone.co.uk/Fonts/Tangut_Variants.html)，尤其 F0445、F002D、F039A、F05F7。笔码据 [N4522](https://www.unicode.org/wg2/docs/n4522.pdf)。字书部位依[数字文海](https://doi.org/10.5281/zenodo.23956653)所记，检字另参《同音》[甲本 51B](https://www.babelstone.co.uk/Tangut/TongyinA/Tongyin_A_51B.jpg)和[乙本 52A](https://www.babelstone.co.uk/Tangut/TongyinB/Tongyin_B_52A.jpg)。夏译《孟子》人名参彭向前[对音字研究](https://www.sinoss.net/uploadfile/2012/0528/20120528024657838.pdf)。
- 俄藏 Tang.109 刊本，据 [Saya Hamanaka 与 Alla A. Sizova，2020](https://www.orientalstudies.ru/rus/images/pdf/journals/WMO_12_2_v.6_2020_04_hamanaka_sizova.pdf#page=12)，页67–68、74–82、83–84。英藏 [Or.12380/2349](https://www.babelstone.co.uk/Tangut/Huaya.html#Or_12380_2349) 据魏安所录纸契红印。黑水城 5949-29、4597 据史金波[《黑水城出土西夏文卖人口契研究》](https://xbbjb.ucass.edu.cn/__local/0/95/8C/F51FE0BE342023A060035AAEF20_AFB484EE_1AC283.pdf#page=2)，页122–123。另参[敦煌“西夏石窟”的年代问题](https://www.dpm.org.cn/Uploads/File/2020/04/07/u5e8bf25fd6df0.pdf#page=10)，页13，未据汉译补夏字。
- 页码、字位与核读范围见本轮来源表。本次不分发第三方书影、词典和全文转录。仓库许可不延及第三方资料。
