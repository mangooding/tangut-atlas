# 附表读法

[在线查阅全部附表，内置西夏字体](https://mangooding.github.io/tangut-atlas/tables.html)。以下链接打开 GitHub 原始表格预览，若缺字请使用在线版。

所有 TSV 文件为 UTF-8，首行列名。西夏字为补充平面字符。按 Unicode 码点读，不可把 UTF-16 的代理项拆开。行数均不含表头。

## 第二十轮

[十四字](https://mangooding.github.io/tangut-atlas/tables.html#ways20) · [三十二法](https://mangooding.github.io/tangut-atlas/tables.html#cycle20) · [试排](https://mangooding.github.io/tangut-atlas/tables.html#route20) · [原四组逆见](https://mangooding.github.io/tangut-atlas/tables.html#reverse20) · [联合阻断](https://mangooding.github.io/tangut-atlas/tables.html#joint20) · [文献先见](https://mangooding.github.io/tangut-atlas/tables.html#date20_heads)

### 读表

- cycle20 的底案沿用“烧糊”及“静”。正文“说、迫、压、岭、刺、斜、高”分别增列直与快、迫、平定、脊梁与山陵、穿刺、歪斜、高。试案只扩大供字选择。异写及切入笔画的细节须查 ways20。“斜”的入、出采用两种形体。旧案和新案不在运算中强制形体一致。
- 局部先把批外字作已知。十四、四百九两种全表核价都计实际给的整字，固定选中的圈内名单，禁止其余指定字另作起字。四百九另给 <img src="../assets/type/17DCA.png" width="29" height="28" align="absmiddle" alt="U+17DCA"> 以补表外 <img src="../assets/type/18225.png" width="29" height="28" align="absmiddle" alt="U+18225">。通取允许所有字另走一般分取。下限表每行必须给至少一字，可选部分互不相交。统计选法只数局部名单，不数全表最优解的总数。route20_cases 按脚本 ADD 顺序从低位编号，每个比特决定一条替代途径。
- route20 各有 5,989 行。无年代从例一去 <img src="../assets/type/17466.png" width="29" height="28" align="absmiddle" alt="U+17466">、<img src="../assets/type/181CF.png" width="29" height="28" align="absmiddle" alt="U+181CF"> 加 <img src="../assets/type/17932.png" width="29" height="28" align="absmiddle" alt="U+17932">。后序纸券另求最少起字，亦只限十四字依案取形。阶段内从已有字同步分轮，跨阶段先看阶段号。切位“给”为整字起点，“案”用所列专案，数字为通行构件序上前一段的长度。未求最短总轮数。date20_order 是兼静、通取且不加七组新案的另例。批外未见字可提前，实见只读 date20_heads 的最早见栏。瓜、钱、碑、牌、印、愿、券、诗、题、珠等简记依 time19、early20，详脚本 plans。
- ways20 以既有词表的两个不同表内字成词。迫案从前邻、后邻各留至少二笔尾段。压案两前邻各留至少三、五笔首段，后段末笔移首而形变。三供法从三前邻分别取至少三笔首段、第二笔、至少六笔首段。四个兼可移的字所借中笔又恰合末段下一笔。统计是依例定条件后的对照。各法均据笔码，不保证实际笔位、传本差异和书写方向。<img src="../assets/type/186D0.png" width="29" height="28" align="absmiddle" alt="U+186D0"> 与 <img src="../assets/type/186D1.png" width="29" height="28" align="absmiddle" alt="U+186D1"> 左件今分形同，N4522 旧码不能逐笔照搬。供字身份与旧笔码两项分验。
- 反切比对沿用前稿四套读音。phon20 依表列方位加一件，区分独立子树与三列中相邻两件。共切须再分明载、承前及以今读直拼三项。hard20 取今旧末件的两组字作笛卡尔积，不将两个字书版本作为两个独立样本。hard20_hold 对每个已知字在两组中同时遮去它本身。“幸”与 <img src="../assets/type/17026.png" width="29" height="28" align="absmiddle" alt="U+17026"> 不补音。
- date20 的先后计数固定用兼静后 2,059 对。七案并试只另算约束下的整字数。joint20 以旧谱容许为最少起字的 1,455 字并集为出发点，按各早见字遍查各晚见组的极小阻断。每一组阻断附闭组或对应单字依赖。再列与每个已知阻断都相交的极小放行集，逐一验证可成字。由放行的单调性排除漏项。该并集不是一份最少解。例一可行列单独检验具体名单。
- reverse20 限原四组二十八个乙各先于甲，再任选四字迟于副。对每个涉及的甲，所选该组非空子集均增一字，另见 <img src="../assets/type/1738A.png" width="29" height="28" align="absmiddle" alt="U+1738A">、<img src="../assets/type/18621.png" width="29" height="28" align="absmiddle" alt="U+18621"> 与 <img src="../assets/type/18534.png" width="29" height="28" align="absmiddle" alt="U+18534"> 或 <img src="../assets/type/1853A.png" width="29" height="28" align="absmiddle" alt="U+1853A"> 同缓时再增一字。下限由两套不交闭组成证，上限为各组可同时实行的补字。若每个甲涉及 k 个乙，其计数因子为 1＋(2ᵏ−1)t，另乘 13＋3t，以 t 的次数计 629 之外的整字数。该式不推广到其余纪年材料。
- 后序发愿文按刊本录文和图版计字，契书据整理者及印文录文定位。表内列字位、短释、检索统计和相互校读结果。题名计一次，未补残字。具体页码和文件散列见 early20_sources 与 hard20_sources。空栏表示不适用、未得或无该项。

表 | 行数 | 内容
---|---:|---
[ways20](ways20.tsv) | 14 | 十四字的供字、分形、笔码、出处与限制。
[ways20_test](ways20_test.tsv) | 4 | 两字取尾、移笔和三供法的全表对照。
[ways20_matches](ways20_matches.tsv) | 230 | 取两尾和移末笔至段首的搭配字。
[ways20_three](ways20_three.tsv) | 109 | 三个二字词的首字依次供笔。
[cycle20](cycle20.tsv) | 150 | 按三种范围重验全部起法。
[cycle20_summary](cycle20_summary.tsv) | 24 | 七组新案逐步加入与整字下限。
[cycle20_options](cycle20_options.tsv) | 128 | 七组新案独立取舍一百二十八种。
[cycle20_orders](cycle20_orders.tsv) | 3,272 | 每组选择下四百零九字的供字和入选次数。
[cycle20_path](cycle20_path.tsv) | 4,950 | 各案十四字和供者在全表试排中的轮次。
[cycle20_cert](cycle20_cert.tsv) | 21,411 | 证明所给整字数已最少的不交闭组。
[cycle20_supply](cycle20_supply.tsv) | 34 | 各档相对旧例一的增减。
[route20](route20.tsv) | 11,978 | 无年代与按后序纸券分组的全表逐轮试排。
[route20_cases](route20_cases.tsv) | 512 | 九条替代取法的五百一十二个子集。
[route20_min](route20_min.tsv) | 2 | 改七条可接通全组的两案。
[route20_proof](route20_proof.tsv) | 674 | 十四字限用所列取法并兼年代分组的下限。
[route20_swap](route20_swap.tsv) | 1,257 | 单取平定及独去平定的闭组与名单。
[phon20](phon20.tsv) | 20 | 单边各添一件的对数及取舍。
[phon20_axes](phon20_axes.tsv) | 30 | 按方位考查两种加件的三字组。
[phon20_pairs](phon20_pairs.tsv) | 2,241 | 逐对全取、共切及须经。
[phon20_gloss](phon20_gloss.tsv) | 16 | 含特定方位构件与余字的汉释比较。
[phon20_hits](phon20_hits.tsv) | 26 | 三字四栏同音的全形加件例。
[phon20_land](phon20_land.tsv) | 24 | 地与土地有关的词例及构件换位。
[phon20_old](phon20_old.tsv) | 9 | 数字文海原有的取件部位逐处复原。
[phon20_places](phon20_places.tsv) | 51 | 词表与平行转录的字位。
[phon20_reads](phon20_reads.tsv) | 143 | 明切、承切与今音直拼。
[hard20_chain](hard20_chain.tsv) | 5 | 全形上加再左加的三字例。
[hard20_cold](hard20_cold.tsv) | 12 | 寒冷、草名与未释字。
[hard20_coldtext](hard20_coldtext.tsv) | 3 | 寒冷、冬、冰在三段释语和诗文中的位置。
[hard20_group](hard20_group.tsv) | 15 | 幸、悟与可比字的同音位置及四栏读音。
[hard20_tests](hard20_tests.tsv) | 3 | 幸字今旧末件按位置逐档查音。
[hard20_match](hard20_match.tsv) | 5 | 今旧两件的共切、同音或同类字对。
[hard20_hold](hard20_hold.tsv) | 17 | 隐去本字的十七次换末对照。
[hard20_sites](hard20_sites.tsv) | 5 | 孟子、论语的查字位置与未决处。
[hard20_sources](hard20_sources.tsv) | 7 | 同音甲乙本原叶及夏译孟子等资料。
[early20](early20.tsv) | 4 | 后序、粮契和契首各自在旧四组的分布。
[early20_paper](early20_paper.tsv) | 33 | 契上实见、拟补与同式对读。
[early20_plate](early20_plate.tsv) | 5 | 发愿文五个字位与图版对校。
[early20_post](early20_post.tsv) | 329 | 后序逐字频次、字位和旧谱关系。
[early20_ranges](early20_ranges.tsv) | 45 | 后序分段计数及录文散列。
[early20_sources](early20_sources.tsv) | 5 | 本次校读的版本、页码和文件散列。
[date20](date20.tsv) | 8 | 固定二千零五十九对的分组比较及起字。
[date20_heads](date20_heads.tsv) | 5,989 | 各字的所录先见、须经与近邻。
[date20_links](date20_links.tsv) | 1,374 | 不同分组可比较的先后。
[date20_order](date20_order.tsv) | 5,989 | 旧法兼静、后序纸券分组的逐步实例。
[date20_pairs](date20_pairs.tsv) | 2,059 | 兼静后原四组须经关系全表。
[date20_proof](date20_proof.tsv) | 5,333 | 按各套分组选取的不交闭组。
[reverse20](reverse20.tsv) | 28 | 二十八对逆见的最短路与提前取法。
[reverse20_cases](reverse20_cases.tsv) | 16 | 碑字副与四字分别或同时改序。
[reverse20_cert](reverse20_cert.tsv) | 1,294 | 两组三字各自与二十八对并验的下限。
[reverse20_paths](reverse20_paths.tsv) | 100 | 各组取舍下先作副的逐字路径。
[reverse20_poly](reverse20_poly.tsv) | 19 | 三十二项限制按最少起字数分档。
[reverse20_upper](reverse20_upper.tsv) | 34 | 十七个迟见字各自添一字的上限。
[joint20](joint20.tsv) | 334 | 各批的单字与联合极小阻断。
[joint20_release](joint20_release.tsv) | 454 | 与极小阻断相交的最小放行名单。
[joint20_summary](joint20_summary.tsv) | 4 | 各组单字、联合阻断与反向试验数。

### 复算第二十轮

沿用前轮本地输入及既有附表。补充材料的名称和散列见 [early20_sources](early20_sources.tsv)、[hard20_sources](hard20_sources.tsv) 及[十九订稿补记](../NOTICE.md#十九订稿补记)。外部资料须另备。默认逐表比对，增加 `--write` 可重建。下列末行只依赖公开附表与仓内模板。

```shell
python scripts/early20.py --inputs ../tangut-inputs
python scripts/hard20.py --inputs ../tangut-inputs
python scripts/phon20.py --inputs ../tangut-inputs
python scripts/joint20.py --inputs ../tangut-inputs
python scripts/reverse20.py --inputs ../tangut-inputs
python scripts/cycle20.py --inputs ../tangut-inputs
python scripts/date20.py --inputs ../tangut-inputs
python scripts/route20.py --inputs ../tangut-inputs
python scripts/ways20.py --inputs ../tangut-inputs
python scripts/viewer.py
```

论文 HTML 待字体就绪后按 CSS 纸张、打印样式与背景生成 PDF，以 `python scripts/pdf20.py 原始打印件.pdf 输出.pdf` 补署名、校正映射并查各页西夏字。

## 第十九轮

[七字六十四法](https://mangooding.github.io/tangut-atlas/tables.html#ring19) · [琴尾的焦痕](https://mangooding.github.io/tangut-atlas/tables.html#burn19_cases) · [圈外取形](https://mangooding.github.io/tangut-atlas/tables.html#unlock19_heads) · [先见与须经](https://mangooding.github.io/tangut-atlas/tables.html#reverse19) · [三字合禁](https://mangooding.github.io/tangut-atlas/tables.html#triple19_cases) · [纪年](https://mangooding.github.io/tangut-atlas/tables.html#time19)

- 十六字取自上一轮全案未通部分。若一组内所有字的每条取法都要用到组内字，则至少须先给一字。遍查 2¹⁶ 个子集，得八个极小互待组。ring19 按指定供字，起字按整字收费，另列组外名单和同数的互不相交组。四组取先见年月，末组未见字容许提前。展示轮次按所举名单同步推演，没有对轮数另作全局优化。四百零九字条件下，表外缺口另给。
- burn19 的两供字均须在圈外，字形限通行构件序，首段和尾段都须非空。方向依词序或其逆。全表对照限定正序、各取前缀、末供与所成字的简释正好倒序。该条件取自观察，不能据命中数估计显著性。burn19_keys 从原七字含焦糊的一半去掉焦糊，原号回查 ring19。逐一复验下限与名单。一般分取原已容许此路，gate18 不改。
- unlock19 另试先成形再充当起字。必给、例一循通行形的两段分取，选形循 small18 固定一例，允许二至三处。先排除所有互待字，再单独尝试复得每字。选形路径中七字以外沿用供字身份，涉及异写者与纯取段实验分读。起始形种和预给整字是两个计量单位。
- role19 可供作整形的字限二十八单件字与前文所论十一字。长字及义类计数都排除四百零九字。共切合检《文海》《合编》甲、乙切，排除本字自切与重字，四音比较原栏无问号的非空全串。role19_pieces 对照拼写声母与分类栏，包含本批。汉释去成对方头括注，所列字样命中其一即计。hard19 按旧笔码建立近形对照，另校 Unicode 新件。late19 中传本位置从平行语料查得。同段中字位自一计。
- reverse19 对每一个迟见甲各有一组乙。仅要求选定乙先于甲时，最少数为 629 加所涉甲数。下限的 647 组互不相交。上限同遮十八甲，各添一字即能成该组全部乙，取并集仍成立。各组大小为 k 时，有 2ᵏ−1 种非空选择。将各组的一次多项式 1＋(2ᵏ−1)t 相乘即可按涉及甲数计数。只在原四组和原取法的 29 对内使用此式。
- triple19 把碑字 <img src="../assets/type/1787C.png" width="29" height="28" align="absmiddle" alt="U+1787C"> 放在珠中三个字之前，按八个子集核验。兼静兼逆一栏同时要求满足旧谱原 29 对及钱文添出的一对。下限中只去掉三字全缓时的一组即可得其余各行下限。上限同遮所有应缓字，存解除限制前的供字次序。time19 各栏先见顺逆均用原 2,071 对，兼取静后的关系变化另见 late19_edges。契年试排两次，对应同一文书。
- 表中空白依字段表示无此项、无材料或未得。术语“先”“后”分别按构形约束和所录文献分组理解。反切、释义、笔码与用例可以互校，不能一律当作彼此独立的证据。

表 | 行数 | 内容
---|---:|---
[ring19](ring19.tsv) | 256 | 七字六十四法逐案放回全表，四种条件下的最少起字。
[ring19_heads](ring19_heads.tsv) | 16 | 十六字各案及在六十四法和十六省字法中的入选次数。
[ring19_locks](ring19_locks.tsv) | 8 | 八对最小互待组。
[ring19_counts](ring19_counts.tsv) | 17 | 十六字各子集按预给字数计数。
[ring19_summary](ring19_summary.tsv) | 12 | 四种条件的三档最少整字数。
[ring19_outside](ring19_outside.tsv) | 16 | 每种条件共用的组外整字名单。
[ring19_cert](ring19_cert.tsv) | 10,232 | 证明各档下限的不相交组。
[ring19_steps](ring19_steps.tsv) | 4,096 | 十六字按各名单复得的轮次与供字。
[burn19_cases](burn19_cases.tsv) | 5 | 十六字从圈外二字词各取一段的五个命中。
[burn19_control](burn19_control.tsv) | 1 | 全表按词序取两首段且字头汉释与末供倒序。
[burn19_heads](burn19_heads.tsv) | 18 | 十六字及烧、糊的形、音、笔码与传本定位。
[burn19_order](burn19_order.tsv) | 409 | 增列烧糊一案后四百零九字的复得次序。
[burn19_keys](burn19_keys.tsv) | 128 | 六字三十二法在四种条件下的上下限。
[burn19_flip](burn19_flip.tsv) | 120 | 左右反置的一百二十对及双向词例。
[unlock19](unlock19.tsv) | 48 | 去十六字以后，三种起法各自能给哪些段。
[unlock19_heads](unlock19_heads.tsv) | 16 | 圈外所取与指定供字法逐字对照。
[unlock19_keys](unlock19_keys.tsv) | 80 | 七个起字允许另拼时的轮次。
[unlock19_path](unlock19_path.tsv) | 1,280 | 逐案逐字所取形段或指定供字。
[unlock19_stock](unlock19_stock.tsv) | 4 | 岭字可以从四种起点另拼。
[unlock19_tail](unlock19_tail.tsv) | 64 | 选形例补回圈外一字后写全的轮次。
[role19](role19.tsv) | 39 | 三十九种整形复用、共切同音与须经。
[role19_counts](role19_counts.tsv) | 30 | 遮去四百零九字后按形段检汉释。
[role19_hits](role19_hits.tsv) | 95 | 含所查形段且汉释命中的字与出处组。
[role19_pieces](role19_pieces.tsv) | 129 | 十种形段的共件字、四读及分类声母。
[hard19_first](hard19_first.tsv) | 48 | 悟、幸与另四十七对近形字。
[hard19_ends](hard19_ends.tsv) | 134 | 校正末件前后分形与旧笔码。
[hard19_lines](hard19_lines.tsv) | 6 | 律令冬草三条索引及论语旁例。
[hard19_trials](hard19_trials.tsv) | 312 | 一顶三列的可检字与候选词数。
[hard19_one](hard19_one.tsv) | 45 | 唯一候选和其他有合音的词例。
[hard19_cut](hard19_cut.tsv) | 3 | 二字词分给两端与顺倒合音的分母。
[late19_options](late19_options.tsv) | 22 | 七字取件假设及各层的供者数。
[late19_few](late19_few.tsv) | 40 | 限定以后所余的少数选项。
[late19_carriers](late19_carriers.tsv) | 17 | 同一件分别联系声母与余音的十七例。
[late19_detail](late19_detail.tsv) | 44 | 供字及对照字的四栏、笔码与切语。
[late19_text](late19_text.tsv) | 25 | 七字词例与传本段内位置。
[late19_forms](late19_forms.tsv) | 5 | 抄与回各异写和海的配合。
[late19_cuts](late19_cuts.tsv) | 5 | 余六笔的五种分界及不同字对数。
[late19_sound](late19_sound.tsv) | 18 | 声韵切分与分件取音的条件复核。
[late19_ends](late19_ends.tsv) | 31 | 末段相关字的形义与笔码。
[late19_reverse](late19_reverse.tsv) | 15 | 禁己或静后原案、改取及兼取的影响。
[late19_edges](late19_edges.tsv) | 12 | 兼取静后可绕过的十二对。
[reverse19](reverse19.tsv) | 29 | 二十九对逆见的最短路与暂缓取法。
[reverse19_groups](reverse19_groups.tsv) | 18 | 迟见十八字单留与单撤的代价。
[reverse19_cert](reverse19_cert.tsv) | 647 | 六百二十九个常闭组与十八个暂缓时的闭组。
[reverse19_union](reverse19_union.tsv) | 18 | 同遮十八字，每组只补一字的复得情形。
[reverse19_cores](reverse19_cores.tsv) | 112 | 仍迫使给足六百四十七字的最小约束子集。
[reverse19_poly](reverse19_poly.tsv) | 19 | 以不同甲数统计所有逆见子集。
[reverse19_single](reverse19_single.tsv) | 11,340 | 单留一组的十八份下限。
[triple19](triple19.tsv) | 3 | 凉州碑副字先于掌珠三字的代价。
[triple19_cases](triple19_cases.tsv) | 24 | 三字八种取舍的三套复验。
[triple19_cert](triple19_cert.tsv) | 1,907 | 合禁时的独立下限。
[triple19_path](triple19_path.tsv) | 509 | 副字及逆见各乙的前置供字逐步追踪。
[early19](early19.tsv) | 3 | 钱文、印背、契内姓名的命中字数。
[early19_at](early19_at.tsv) | 31 | 三件三十一格逐格校对。
[early19_sources](early19_sources.tsv) | 5 | 五种资料的定位、散列和纪年取舍。
[time19](time19.tsv) | 13 | 四组、钱印、月诗、两种契年和未见后置的起字数。
[time19_at](time19_at.tsv) | 266 | 相关字的最早见组和起字地位。
[time19_pairs](time19_pairs.tsv) | 812 | 沿用旧谱二千零七十一对，按各套分组辨先后。
[time19_proof](time19_proof.tsv) | 9,507 | 十三次求解的闭组与入选字。

### 复算第十九轮

沿用第十八轮的本地材料。补充文件的名称、散列和取段见 [early19_sources](early19_sources.tsv)。来源及范围见[十八订稿补记](../NOTICE.md#十八订稿补记)。字库、转录和影印本等第三方输入须另备。下列命令默认重算并比对已发表的表，另加 `--write` 才改写。仅重建查字谱和附表页可直接运行最后一行。

```shell
python scripts/ring19.py --inputs ../tangut-inputs
python scripts/unlock19.py --inputs ../tangut-inputs
python scripts/burn19.py --inputs ../tangut-inputs
python scripts/role19.py --inputs ../tangut-inputs
python scripts/hard19.py --inputs ../tangut-inputs
python scripts/late19.py --inputs ../tangut-inputs
python scripts/early19.py --inputs ../tangut-inputs
python scripts/reverse19.py --inputs ../tangut-inputs
python scripts/time19.py --inputs ../tangut-inputs
python scripts/triple19.py --inputs ../tangut-inputs
python scripts/viewer.py
```

待仓内论文 HTML 的字体就绪，按打印样式、背景与 CSS 纸张打印，再以 `python scripts/pdf19.py 原始打印件.pdf 输出.pdf` 补署名、校正字符映射并核对各页西夏字。

## 第十八轮

[八字考按](https://mangooding.github.io/tangut-atlas/tables.html#eighteenth) · [取形复验](https://mangooding.github.io/tangut-atlas/tables.html#hard18_hold) · [七组同切](https://mangooding.github.io/tangut-atlas/tables.html#family18_full) · [杂字列件](https://mangooding.github.io/tangut-atlas/tables.html#hand18_parts) · [异形下限](https://mangooding.github.io/tangut-atlas/tables.html#small18) · [起字先后](https://mangooding.github.io/tangut-atlas/tables.html#gate18_pairs)

- **个案。** 八字都是事后拟出的宽取。词号沿用原表次序。<img src="../assets/type/17026.png" width="29" height="28" align="absmiddle" alt="U+17026"> 甲丙按笔段并调整横画所盖范围，乙依今形三列补一横。hard18_hold 将标以本字的双件分为两个单件，再分别开放一条取法。三案共享证据。<img src="../assets/type/184E7.png" width="29" height="28" align="absmiddle" alt="U+184E7"> 的调值 0、问号和空值均不当作读音。
- **切语。** 前两栏依次为李、龚，后两栏同前稿。直拼用 bridges.partition，不把异写或记号差别擅改为同音。上字取声母，下字取余音，未写声母的 er4 在另表单列。family18_hits 要求框内至少三字共切、四栏各同，不要求同框各字全同。family18_full 要求全同。框保留构形运算符，换位按末端件在构形描述中的次序。旧同类按旧版声母和小类，新同类按新版同音编号。李号见原字表。表中异号是字形资料内号。
- **释文。** family18_gloss 只检汉释所含字样，含件和其余分开。family18_position 去掉本字和四个例字，另去成对【】内文，按任位、相同列位、末层三列、无顶三列复查。较宽的同列一项只识别描述中可直接定位的连续终端件。检得字样不等于属于同一义类。例字据魏安所排次序，杂字部类和例字的实际列位分别记载。
- **异形。** small18 的最小值先求单件种数，固定通行的二十八个单件字，不许其余字降成一件。给段限单件或相邻双件，整字成后可以提供任一连续段。选用至少两处、至多三处不同来源。九双件下限以 648 种件为条件。639 是一例的给项数。small18_order 的出处逐字对应方法栏的字或段，双件以所涉字标记。此例不调用任何宽取。
- **先后。** gate18 仍用通行构件序，补案作为供字条件整条纳入，含仅适于异写者。例一等 186 例用来证明可换范围。另有不交组下限和逐字禁用检验。须经仅指不限制书证时从最少名单出发的必要次序。date18 允许末组未见者提前使用。四组之外依次加入 1173 笛谱款、1185 月诗、1188《同义》题记。1175 印背未再添字。合校假设及十段等为对照。root18_swap 只换固定名单内的一处，首阻组空白表示全通。瓜州阶段生成的字未必见于瓜州原件。

表 | 行数 | 内容
---|---:|---
[eighteenth](eighteenth.tsv) | 8 | 本轮八字的字形、音证、供字和考按。
[eighteenth_cycles](eighteenth_cycles.tsv) | 3 | 专用试案中互待的十六字和共同次序。
[eighteenth_keys](eighteenth_keys.tsv) | 192 | 从互待组另给七字的选法。
[eighteenth_order](eighteenth_order.tsv) | 409 | 原四百零九字在三种取舍下的轮次。
[hard18_cases](hard18_cases.tsv) | 1 | <img src="../assets/type/17026.png" width="29" height="28" align="absmiddle" alt="U+17026"> 的三案及所缺。
[hard18_notes](hard18_notes.tsv) | 1 | <img src="../assets/type/17026.png" width="29" height="28" align="absmiddle" alt="U+17026"> 前稿与本稿差别。
[hard18_source](hard18_source.tsv) | 5 | 核对 N4522 拟位、书号及今码。
[hard18_trial](hard18_trial.tsv) | 3 | 三条取笔或取件路径。
[hard18_test](hard18_test.tsv) | 16 | 二字词、笔序和末对倒置的分母。
[hard18_hold](hard18_hold.tsv) | 4 | 单撤双件及逐案复得原字。
[hard18_front](hard18_front.tsv) | 7 | 罕见共首两列、三列的七对。
[hard18_pair](hard18_pair.tsv) | 2 | 放宽首件范围的音类对照。
[hard18_luck](hard18_luck.tsv) | 194 | 幸与悟及各对照字的形音。
[hard18_filter](hard18_filter.tsv) | 9 | 末件分法、声韵调可核数。
[lex18_cases](lex18_cases.tsv) | 7 | 其余七字各案及限制。
[lex18_notes](lex18_notes.tsv) | 7 | 七字按语。
[lex18_hits](lex18_hits.tsv) | 61 | 对照命中及取件出处。
[lex18_readings](lex18_readings.tsv) | 29 | 字头、同词字与切字的音义比对。
[lex18_test](lex18_test.tsv) | 16 | 七案的十六项事后检验。
[hand18_count](hand18_count.tsv) | 4 | 杂字各部列件对读。
[hand18_compare](hand18_compare.tsv) | 4 | 各形逐层筛例。
[hand18_heads](hand18_heads.tsv) | 72 | 所考各形和异写的逐件照应。
[hand18_parts](hand18_parts.tsv) | 56 | 直接相关的列件、例字、格号和分歧。
[hand18_whole](hand18_whole.tsv) | 49 | 整字作旁三十八字与二十八个单件字的并集。
[hand18_trials](hand18_trials.tsv) | 16 | 一顶三列字和重点字的逐件对读。
[hand18_flute](hand18_flute.tsv) | 15 | 笛谱年款与谱侧数字分列。
[hand18_sources](hand18_sources.tsv) | 3 | 魏安两种整理、末叶与取段校验。
[family18_heads](family18_heads.tsv) | 14 | 四组十四字新旧同音及韵类。
[family18_join](family18_join.tsv) | 32 | 四组共同的切语，每条分四栏拼读。
[family18_zero](family18_zero.tsv) | 2 | 三宅栏元音起首的下字另试。
[family18_forms](family18_forms.tsv) | 6 | 原四组另写及其出处。
[family18_more](family18_more.tsv) | 4 | 改用异写所见同框字，按对应写法列行。
[family18_slots](family18_slots.tsv) | 3 | 三种换件位置的样本与命中数。
[family18_hits](family18_hits.tsv) | 33 | 每框内至少三字共切且四栏同音，保留同框余字数。
[family18_full](family18_full.tsv) | 24 | 全框皆同切同音的七组二十四字。
[family18_swap](family18_swap.tsv) | 3 | 三种替换在其余各件不变时有多少异写。
[family18_gloss](family18_gloss.tsv) | 32 | 按汉释字样查含件与不含件两组。
[family18_grass](family18_grass.tsv) | 70 | 从草件且释文有草的字。
[family18_position](family18_position.tsv) | 12 | 撤去五字，分位置检释义和新同音小类。
[small18](small18.tsv) | 3 | 三种异写范围下构件种数的最小值。
[small18_blocks](small18_blocks.tsv) | 10 | 至少须给一段的九组与异写分支。
[small18_choices](small18_choices.tsv) | 128 | 达到形种下限的全部选集相对必用部分所添八件。
[small18_forms](small18_forms.tsv) | 200 | 一例选取的二百个异写、编号及出处。
[small18_must](small18_must.tsv) | 640 | 必用单件与迫使它入选的字。
[small18_need](small18_need.tsv) | 22 | 尚不能用必用件拼全的二十二字。
[small18_order](small18_order.tsv) | 5,989 | 四轮选形、出处和所取各段。
[small18_supply](small18_supply.tsv) | 639 | 二十八整字、六百零二单件、九双件。
[gate18](gate18.tsv) | 5,989 | 全谱取件依赖、最少起字地位和试演层次。
[gate18_all](gate18_all.tsv) | 4,445 | 同禁一字的上下限及排除见证。
[gate18_all_steps](gate18_all_steps.tsv) | 186 | 随名单逐次缩小的须经关系范围。
[gate18_blocks](gate18_blocks.tsv) | 629 | 互不相交的六百二十九组。
[gate18_proof](gate18_proof.tsv) | 186 | 达到下限的各份举例相对于旧例一的改动。
[gate18_joint](gate18_joint.tsv) | 60 | 六十组合禁关系再核。
[gate18_dated](gate18_dated.tsv) | 647 | 依四组先见的六百四十七个不交组。
[gate18_order](gate18_order.tsv) | 5,989 | 依四组先见的一份完整顺序。
[gate18_pairs](gate18_pairs.tsv) | 2,071 | 十六订与十七订的须经关系和先见顺逆。
[date18](date18.tsv) | 9 | 九项先见条件及上、下限。
[date18_links](date18_links.tsv) | 914 | 各次可辨先后的依赖。
[date18_proof](date18_proof.tsv) | 28,249 | 四十三次复算的不交组及起字证书。
[date18_sensitivity](date18_sensitivity.tsv) | 16 | 四组和加月诗下单纳、单撤各案。
[root18](root18.tsv) | 28 | 二十八字的整旁证据和八对同切同音。
[root18_path](root18_path.tsv) | 72 | 乐字换起点后四组逐轮所取，节录相关九字。
[root18_swap](root18_swap.tsv) | 16 | 四组和加月诗各换八种起法的结果。

### 复算第十八轮

沿用上轮本地输入。新增三份资料的文件名、取段和散列见 [hand18_sources](hand18_sources.tsv)，两份 PDF 用 pypdf 6.21.4。来源及授权范围见[十七订稿补记](../NOTICE.md#十七订稿补记)。仓库根目录运行下列命令。研究脚本默认复核已有表，另加 `--write` 才写表。仅复核 409 字专用谱可直接运行 eighteenth.py。viewer.py 按表重建两个页面。

```shell
python scripts/hand18.py --inputs ../tangut-inputs
python scripts/small18.py --inputs ../tangut-inputs
python scripts/hard18.py --inputs ../tangut-inputs
python scripts/lex18.py --inputs ../tangut-inputs
python scripts/eighteenth.py
python scripts/family18.py --inputs ../tangut-inputs
python scripts/gate18.py --inputs ../tangut-inputs
python scripts/date18.py --inputs ../tangut-inputs
python scripts/root18.py --inputs ../tangut-inputs
python scripts/viewer.py
```

论文按仓内 HTML 打印，待内嵌字体就绪后采用打印样式、背景和 CSS 纸张。用 `python scripts/pdf18.py 原始打印件.pdf 输出.pdf` 补署名、校正跨代理项边界的字符映射并逐页检查。

## 第十七轮

[待考字](https://mangooding.github.io/tangut-atlas/tables.html#seventeenth) · [独件](https://mangooding.github.io/tangut-atlas/tables.html#solo17) · [同切字](https://mangooding.github.io/tangut-atlas/tables.html#family17_heads) · [声义对读](https://mangooding.github.io/tangut-atlas/tables.html#swap17_mean) · [书证](https://mangooding.github.io/tangut-atlas/tables.html#hand17_hits) · [先后](https://mangooding.github.io/tangut-atlas/tables.html#gate17_pairs)

### 三种问题

1. **何以取形。** 旧表 sixteenth 中待证的 21 字都列在 seventeenth。“少”是疑难字中旁证最少的三字，“难”是另外两字。“宽取”保留供字的暂拟理由和反例。加入这 13 项后，专用供字谱有 401 案，其中 385 字可从组外起步，16 字互待。再给 7 字可解，有 64 种最少给法。此数不含 8 个待证字。
2. **何以成形。** frames17 沿用 5,989 字和校过四字的构件序。只取完整分枝，另准从三支并列结构中合取相邻两支。每次用两个或三个不同出处，上轮所成供下轮用。先给 28 个单件字与其余 659 个单件，余 116 字，按未可取的多件形段相联成 83 组。各组即使先给组外所有字仍须补段。给定形段须出自表中一字的可取局部，一段最多补一组。“+”开头的标识是独立给定的段，可以再从中取合规局部。219 项局部试验成功的段中各组选一个，撤去被覆盖的单件再演算，实得 566 单件及 83 段，六轮写全。这只证明补段数的下限。swap17 则按前稿 pieces16 的连续取形法。替换 20 字时，逐字采用 swap17_forms 中首个无新增件且供者成段的异写。覆盖的是同一批字头，原形不必都能重现。
3. **何者须先有。** gate17 沿用两字连续取件及逐条列明的补案。632 个不交组给出下限，186 份达到该下限的名单用来检验可换性，不代表全部解。1,976 对依赖含传递关系，去传递后 1,437 对。return17 固定一份名单逐个尝试改给局部，所留 69 整字与无生成式而牵连别字的 69 字只重合 14 字。roots17 分别列明两个集合。

### 读表限制

- **独件。** 独见按一个字头计算。85 种是前稿先给形段内的子集，独件全表有 107 种。solo17_other 的“结构可读”为 0 时仅据字串检出，不认定上下左右。solo17_code 只取整字总笔数相等的记录，供段中每件须有两个字以上同码且无异码。笔码相合仍可能异形。异写按魏安表，未据此合并字头。
- **共切。** family17 保留同一构形描述中除末件外的所有位置和结构符号，至少三字方成组。“并查”合用《文海》与《合编》两栏有效反切，剔去含本字或上下字相同的组合。family17_hold 将一字遮住，对其余字求交，按可核的留出字计次数，组内试验相互有关。swap17_mean 只检索指定汉字，排除四组十四字及无可读释义者，保留词义、专名和括注混在一起的局限。
- **纪年。** date17 各行组数不同，末组恒为未见者，可先写。加月诗一例从 1 到 8 依次是瓜州、碑、木牌、印背、月诗正文及款、同义题记、掌中珠、未见。只加款一例不含月诗正文。“合校假设”另将《锦合辞》合校正文系于 1187 年，只作对照。roots17_ban 依 670 字名单试禁，阶段 2、5、8 各自与该阶段的原得数比较。族中失包括被禁字。碑上同现只说明各字至迟已见，不能排列同碑造字先后。

表 | 行数 | 内容
---|---:|---
[seventeenth](seventeenth.tsv) | 21 | 二十一字复核、分组、供字、取法和限制。
[seventeenth_order](seventeenth_order.tsv) | 409 | 四百零九字三种取舍下的逐字轮次。
[seventeenth_cycles](seventeenth_cycles.tsv) | 3 | 互待字、另给数与共有的先后关系。
[seventeenth_keys](seventeenth_keys.tsv) | 128 | 另给七字的六十四种选择及旧案对照。
[hard17_cases](hard17_cases.tsv) | 4 | 四个疑难字的宽取案。
[hard17_notes](hard17_notes.tsv) | 5 | 五个疑难字逐字审案。
[hard17_search](hard17_search.tsv) | 8 | 五字笔形与反切试验的分母和命中。
[hard17_sound](hard17_sound.tsv) | 12 | 两个字四栏分取读音的逐栏核对。
[hard17_trial](hard17_trial.tsv) | 4 | 律令三处冬草及同段可供中部笔码的字。
[hard17_reduce](hard17_reduce.tsv) | 25 | 省左后余码合于短字的对照。
[hard17_luck](hard17_luck.tsv) | 31 | 幸和悟的反切、同中件及调类。
[lex17_cases](lex17_cases.tsv) | 9 | 其余十六字的九项宽取。
[lex17_notes](lex17_notes.tsv) | 16 | 十六字的理由与反例。
[lex17_test](lex17_test.tsv) | 5 | 取词与取切的五项全表比较。
[lex17_words](lex17_words.tsv) | 6 | 四字按词分取的全部相合词条。
[hand17_counts](hand17_counts.tsv) | 3 | 刻本、款文和残卷核对范围。
[hand17_hits](hand17_hits.tsv) | 106 | 两种文献中有关字的段内位置及总格次。
[hand17_months](hand17_months.tsv) | 12 | 十二月两种语式的月名及合编词号。
[hand17_sources](hand17_sources.tsv) | 2 | 来源、取段及文字散列。
[frames17_control](frames17_control.tsv) | 90 | 给定九十条原对，比较三种取段条件。
[frames17_groups](frames17_groups.tsv) | 219 | 八十三组及每种能让全组写出的单一补段。
[frames17_supply](frames17_supply.tsv) | 677 | 只依分层取形所给的整字、单件与形段。
[frames17_order](frames17_order.tsv) | 5,989 | 分层取形的逐字构形、轮次和出处。
[solo17](solo17.tsv) | 107 | 一百零七个独见构件及其异写和同码线索。
[solo17_other](solo17_other.tsv) | 54 | 表外字头与别字异写的复现。
[solo17_code](solo17_code.tsv) | 31 | 整字笔码与构件笔数合计相等时所得的同码段。
[swap17_forms](swap17_forms.tsv) | 31 | 二十六字的三十一项异写与成段检查。
[swap17](swap17.tsv) | 3 | 以两字、二十字的异写同时替换后的全谱复算。
[swap17_mean](swap17_mean.tsv) | 11 | 去掉同切四组后另查末件与汉释。
[family17](family17.tsv) | 410 | 四百一十个只换末件的完整组。
[family17_sub](family17_sub.tsv) | 38 | 同切达到三字的子集与全组标记。
[family17_heads](family17_heads.tsv) | 14 | 共切四组的十四字及拟音、词号和书证。
[family17_check](family17_check.tsv) | 12 | 四组共形及单件的组外同切、同音反查。
[family17_hold](family17_hold.tsv) | 98 | 遮去一个字再核共切和四栏同音。
[family17_parts](family17_parts.tsv) | 9 | 同切三字的相邻部分能否整取。
[family17_start](family17_start.tsv) | 9 | 三字补一段后可从哪一字起步。
[family17_trio](family17_trio.tsv) | 3 | 坟墓、第四、捣三字的音形和异写。
[gate17](gate17.tsv) | 5,989 | 十六订谱全表的起字地位与依赖。
[gate17_blocks](gate17_blocks.tsv) | 632 | 六百三十二个不交组与例一所取。
[gate17_proof](gate17_proof.tsv) | 186 | 达到下限的整字起步例。
[gate17_all](gate17_all.tsv) | 4,404 | 逐项核查依赖与可免的实例。
[gate17_all_steps](gate17_all_steps.tsv) | 186 | 排除非必要关系的上下界。
[gate17_pairs](gate17_pairs.tsv) | 1,979 | 两版共有及新增、撤去的依赖与先见次序。
[gate17_joint](gate17_joint.tsv) | 60 | 早先六十项合禁的复核。
[gate17_dated](gate17_dated.tsv) | 649 | 依原四组先见的起字下限与所取。
[gate17_order](gate17_order.tsv) | 5,989 | 按原四组先见推演的逐字取形。
[return17](return17.tsv) | 21 | 固定六百三十二个出处改给局部，逐案试撤。
[return17_seed](return17_seed.tsv) | 632 | 固定名单下的单试、实取和写回轮次。
[return17_order](return17_order.tsv) | 5,989 | 六十九整字和五百六十三段的逐轮写回。
[date17](date17.tsv) | 9 | 九种先见分组和取件规则的对照。
[date17_links](date17_links.tsv) | 892 | 逐个方案按先见次序可分顺逆的依赖。
[date17_poem](date17_poem.tsv) | 501 | 月诗新入本组及起字选择变化所涉字。
[date17_proof](date17_proof.tsv) | 5,876 | 分组推演的下限证据和达到下限的例证。
[roots17](roots17.tsv) | 124 | 两组各六十九字的交并及二十八单件字。
[roots17_sound](roots17_sound.tsv) | 8 | 六个单件字与别字同切又同音的八对。
[roots17_insect](roots17_insect.tsv) | 14 | 虫字一族十四字的读音、近前及先见。
[roots17_ban](roots17_ban.tsv) | 12 | 依加诗例分阶段禁去虫、类或两字同禁。
[roots17_stele](roots17_stele.tsv) | 6 | 类字供中件时可同取的六个碑字。

### 复算第十七轮

旧输入与公开表继续沿用。新增两份转录网页的文件名、取段和出处见 [来源说明](../NOTICE.md#十六订稿补记) 和 [散列](hand17_sources.tsv)。从仓库根目录依次运行下列命令，默认比对已有结果。要重新写表，在相应研究脚本后加 `--write`。seventeenth.py 可以只据公开表复算 409 字专用供字谱。viewer.py 会直接写回检索页和附表页。

```shell
python scripts/hard17.py --inputs ../tangut-inputs
python scripts/lex17.py --inputs ../tangut-inputs
python scripts/seventeenth.py
python scripts/hand17.py --inputs ../tangut-inputs
python scripts/frames17.py --inputs ../tangut-inputs
python scripts/solo17.py --inputs ../tangut-inputs
python scripts/family17.py --inputs ../tangut-inputs
python scripts/swap17.py --inputs ../tangut-inputs
python scripts/gate17.py --inputs ../tangut-inputs
python scripts/return17.py --inputs ../tangut-inputs
python scripts/date17.py --inputs ../tangut-inputs
python scripts/roots17.py --inputs ../tangut-inputs
python scripts/viewer.py
```

## 第十六轮

[33 字考按](https://mangooding.github.io/tangut-atlas/tables.html#sixteenth) · [纯形逐轮](https://mangooding.github.io/tangut-atlas/tables.html#pieces16_order) · [单件字](https://mangooding.github.io/tangut-atlas/tables.html#role16_roots) · [原法逐轮](https://mangooding.github.io/tangut-atlas/tables.html#return16_order) · [合校字位](https://mangooding.github.io/tangut-atlas/tables.html#hand16_solo) · [草名两案](https://mangooding.github.io/tangut-atlas/tables.html#chain16)

取 fifteenth 所有待证字。少 6 字、难 4 字、余 23 字互不重叠，前两组合为疑难。分别宽取 3、2、7 字。新案都列为待验证假说。供字栏按取用顺序连写，多种取法用空格分隔。四栏依次为李、龚、三宅、克氏。词号依原词表，从 1 起计。反切据录文，拟音栏的异同按原表字符串比较。词例取义依整词，不能把双字汉译直接逐字分配。

### 怎样读四种推导

- **从别的整字取件**。pieces16_local 暂以本字以外所有整字为供者，每个供者只取一个连续段，遍试分界，记录最少数和一例。0 表示未找到，含一件成字无法二分的情况。独见段的出处按十四订版本固定，以便复查原来的 355 字。一个例字的“独件”与“独见段”分别按单件和连续段统计。含有独件的 85 字在此条件下均无解。
- **纯形对照**。把所有补案关掉。28 个单件整字先给，另给单件和连续双件，不给更长片段。每次从两个或三个不同出处各取一段，预给的段也算一个出处。字和以它命名的预给段只算同一出处。pieces16_supply 标明每个记号的实际内容。“字”表示已写出整字，“段”只用预给部分。单件以构件码位标识，双件以其出处字标识。纯形表只衡量组合能力。pieces16_mixed 另按原有的 655 种件并用第十五轮以前及该轮补案，不并入本次十二案。
- **十四对为什么是下限**。全给单件还余 21 字。依 pieces16_pairs 分十四组。每组都在组外字全给的条件下验证无法写出第一个字。任何能使本组开头的双件须在本组某字中相邻，十四组的相邻双件集合互不相交。再从各组选一对同时演算，确能写出全部字。因此在只许单件整字、单件和双件作输入且不许增加别的整字的模型中，十四对为恰可达到的下限。局部试验的“全组成”只指组外全给，不保证任意十四对都能互配。
- **原法及分组**。gate16 是整字起步的主谱。限两源连续取件，另可使用已列供字的补案。gate16_pairs 去传递为 1 才是直接关系。gate16_order 按瓜州、凉州碑、木牌、掌中珠分组，四组未见者可以先用。return16 只试固定一份最少名单，每个出处至多留一段，须写回原字。分组、固定名单、允许任意三取的结果不得混读。

### 书证与反例

《新集锦合辞》的正文用合校本计联和格。date16 的“合校假设”把合校正文整批排到 1187 年，只作对照，不推定底本每一字的年代。date16_links 的组号从 1 起，随“取法”改变。chain16 保持相同的省中规则，只把草名案的一位供者换成碑先见的同音同切字。所列轮次为阶段内轮次，未换供者的主谱仍保留四个新增逆例。role16_mean 中“同词复见本件”为 1 表示同词还可从别字或重写的原字找到该件，不能单凭此词把意义归给所考字。

表 | 行数 | 内容
---|---:|---
[sixteenth](sixteenth.tsv) | 33 | 余下三十三字取形、书证及未取理由。
[sixteenth_order](sixteenth_order.tsv) | 409 | 四百零九字在三种取舍下的轮次。
[sixteenth_cycles](sixteenth_cycles.tsv) | 3 | 互待的十四字与最少起步数。
[sixteenth_keys](sixteenth_keys.tsv) | 64 | 每种取法最少起步的全部选择。
[rare16_cases](rare16_cases.tsv) | 3 | 六个少证字中的三项宽取。
[rare16_notes](rare16_notes.tsv) | 6 | 少证六字考按。
[rare16_scan](rare16_scan.tsv) | 11 | 分界、相邻字序与段内位置。
[rare16_at](rare16_at.tsv) | 13 | 相邻字序在传本中的位置。
[rare16_links](rare16_links.tsv) | 2 | 两词共字的竞争例。
[rare16_insert](rare16_insert.tsv) | 131 | 双字词的首字嵌入次字局部。
[rare16_luck](rare16_luck.tsv) | 10 | 以大幸的上字作取音反例。
[rare16_tail](rare16_tail.tsv) | 2 | 两种末件的韵调可配范围。
[other16_notes](other16_notes.tsv) | 27 | 其余二十七字的取舍。
[other16_cases](other16_cases.tsv) | 9 | 九项宽取的切口和限制。
[other16_test](other16_test.tsv) | 13 | 反切、三取、省形的全表对照。
[other16_matches](other16_matches.tsv) | 14 | 取笔位置与音参字。
[other16_orders](other16_orders.tsv) | 6 | 切字换遍六序的命中字。
[hand16](hand16.tsv) | 8 | 合校本及写本、刻印材料的取样范围。
[hand16_at](hand16_at.tsv) | 256 | 逐字所在联、句、列及位置。
[hand16_solo](hand16_solo.tsv) | 355 | 三百五十五个出处在锦合辞和别本的字位。
[hand16_cross](hand16_cross.tsv) | 5 | 锦合辞上下两句互换位置的字。
[hand16_sound](hand16_sound.tsv) | 14 | 山嘴沟缘起偈与居庸关异本。
[hand16_sources](hand16_sources.tsv) | 3 | 三份网页的选段和散列。
[pieces16](pieces16.tsv) | 11 | 输入形段和允许的供形方法逐项比较。
[pieces16_local](pieces16_local.tsv) | 5,989 | 只从别的整字取段最少要几字。
[pieces16_unique](pieces16_unique.tsv) | 355 | 独见段分类、同时替换及写回。
[pieces16_pairs](pieces16_pairs.tsv) | 57 | 十四组的全部相邻双件逐项检验。
[pieces16_supply](pieces16_supply.tsv) | 674 | 纯形和兼用前案的两份输入。
[pieces16_order](pieces16_order.tsv) | 5,989 | 停用补案的纯形对照逐轮记录。
[pieces16_mixed](pieces16_mixed.tsv) | 5,989 | 用前版六百五十五种件兼许补案。
[role16_roots](role16_roots.tsv) | 28 | 二十八个单件字的同音、同切者。
[role16_sound](role16_sound.tsv) | 19 | 单件字同音的十九对。
[role16_mean](role16_mean.tsv) | 134 | 六个构件的汉译用字及同词复见标记。
[role16_at](role16_at.tsv) | 30 | 重点字的四栏、反切及词号。
[role16_frames](role16_frames.tsv) | 219 | 排除最多共同后件后的参照字。
[role16_parts](role16_parts.tsv) | 11 | 同切诸字按构件长短分查。
[gate16](gate16.tsv) | 5,989 | 十五订谱的全部起点地位与依赖。
[gate16_blocks](gate16_blocks.tsv) | 637 | 六百三十七个互不相交的必取组。
[gate16_proof](gate16_proof.tsv) | 186 | 等于下限的各组整字实例。
[gate16_all](gate16_all.tsv) | 4,334 | 各项依赖与最初可免例。
[gate16_all_steps](gate16_all_steps.tsv) | 186 | 逐步排除非必要关系的界限。
[gate16_pairs](gate16_pairs.tsv) | 1,926 | 两订谱的依赖及书证先后。
[gate16_joint](gate16_joint.tsv) | 60 | 原六十项合禁的复核。
[gate16_dated](gate16_dated.tsv) | 652 | 依原四组先见取字的下限证明。
[gate16_order](gate16_order.tsv) | 5,989 | 按原四组先见写出的逐字取形。
[return16](return16.tsv) | 20 | 撤六段、补整字及逐案撤去的影响。
[return16_seed](return16_seed.tsv) | 637 | 固定六百三十七个出处后的整字和形段。
[return16_order](return16_order.tsv) | 5,989 | 六十九整字和五百六十八段的推演。
[date16](date16.tsv) | 7 | 七种书证和临时取法的试算。
[date16_links](date16_links.tsv) | 551 | 分组可比的依赖字对及顺逆。
[date16_proof](date16_proof.tsv) | 4,566 | 每种次序的互不相交字组。
[chain16](chain16.tsv) | 24 | 同切供者互换后的三种试验。
[chain16_donors](chain16_donors.tsv) | 4 | 草名下字的四种可比来源。
[chain16_order](chain16_order.tsv) | 5,989 | 换供者、用十段及五组三取的逐字记录。
[chain16_proof](chain16_proof.tsv) | 1,930 | 换供者后各项下限和达到下限的取字。

### 复算第十六轮

原始输入沿用前版，新增三份网页见 [来源和取段](../NOTICE.md#十五订稿补记) 与 [散列](hand16_sources.tsv)。按下列次序从仓库根目录运行。默认核对表格，加入 `--write` 才写表。只复算 409 字的组内循环可运行 sixteenth.py。viewer.py 用公开表生成查字页与附表页，会直接写回两个 HTML 文件。新轮脚本依赖旧表，请保留已发布的原始表名。

```shell
python scripts/rare16.py --inputs ../tangut-inputs
python scripts/other16.py --inputs ../tangut-inputs
python scripts/pieces16.py --inputs ../tangut-inputs
python scripts/sixteenth.py
python scripts/hand16.py --inputs ../tangut-inputs
python scripts/role16.py --inputs ../tangut-inputs
python scripts/gate16.py --inputs ../tangut-inputs
python scripts/return16.py --inputs ../tangut-inputs
python scripts/date16.py --inputs ../tangut-inputs
python scripts/chain16.py --inputs ../tangut-inputs
python scripts/viewer.py
```

## 第十五轮

[46 字逐案](https://mangooding.github.io/tangut-atlas/tables.html#fifteenth) · [起字下限](https://mangooding.github.io/tangut-atlas/tables.html#gate15) · [试换形段](https://mangooding.github.io/tangut-atlas/tables.html#reduce15) · [三取再省](https://mangooding.github.io/tangut-atlas/tables.html#three15_reverse) · [六种条件](https://mangooding.github.io/tangut-atlas/tables.html#date15)

从 fourteenth 中取出所有待证字。“少”7 字和“难”9 字合为疑难 16 字，“余”30 字。依次宽取 1、5、7 字。反切、词伴和笔码允许提出候选，不能据合形一项认定当初确实从该字取笔。四栏次序为李、龚、三宅、克氏。供字按取用次序连写，空格隔开不同方案。取舍见“限制”和“核查”。fifteenth_order 的空值须结合无案与循环互待两种情况读。

### 三种先后分别查哪一张表

1. **一般取件条件**。gate15_pairs 收两订稿并集，限“十四订”为 1 才是本版 1,783 对。再限“去传递”为 1，余 1,362 对。先见顺、逆只计两端有书证且分处异组的字。gate15_order 为依四组先见所作的一解。首见留空表示四组未见，仍可先用。起字地位指符合条件的最少解，轮次只属于某一解。
2. **长短两形能否倒排**。three15 系列沿十三订谱固定原例，十段先用，每组指定一个长形，容许三个已经写出的不同整字分供。两份逐字表皆先写长形，前表另拼短形，后表改换首组中两长形的先后，并从长形直接省出三个短形。对照 reduce15_order 中先短后长的次序时，须同时改变起点和规则。date15 按十四订谱另验下限，不能将试加的三取当作原谱常规。
3. **给定局部能否写回出处**。nucleus15 固定前稿 644 个出处。reduce15 去掉雨露一字，固定 643 个出处。每个出处保留整字或至多一个非空、非整形的连续段。列“保留原段”“改一段”空白即给整字。“段段”“字段”等分别标明两端在使用时的身份。段的出处字只是标签，未生成前不能以它充作整字。两个给法都写回全部出处。68 是换一段后这份固定名单的整字下限，所选 575 段互不相同，其中 355 段仅在本字中见。撤案表固定其余输入，所缺不代表重新择取后的最少数。

《碎金》按去序、题、款后的正文计第 1 至 1,000 位。残片原标和实录对齐分列，同一底本的不同转录不重复计年。印背只取乾祐六年年款。未将无确年习字纸纳入纪年排序。

表 | 行数 | 内容
---|---:|---
[fifteenth](fifteenth.tsv) | 46 | 四十六字的供字、反切、词例与取舍。
[fifteenth_order](fifteenth_order.tsv) | 409 | 四百零九字各案的写出轮次。
[fifteenth_cycles](fifteenth_cycles.tsv) | 3 | 遮去本轮试案后的互待环。
[fifteenth_keys](fifteenth_keys.tsv) | 48 | 每种口径下的全部最小起步组合。
[rare15_notes](rare15_notes.tsv) | 7 | 旁证最少七字逐字考按。
[rare15_cases](rare15_cases.tsv) | 1 | 由天窗两写拼接的一案。
[rare15_test](rare15_test.tsv) | 14 | 同一上字同一汉译下的分供试验。
[rare15_hits](rare15_hits.tsv) | 7 | 两端合形的字对和切位。
[rare15_three](rare15_three.tsv) | 6 | 三个下字所成的有序字对。
[rare15_window](rare15_window.tsv) | 8 | 提案笔序、索引与合编对校。
[rare15_lower](rare15_lower.tsv) | 7 | 悟作反切下字的七处。
[rare15_luck](rare15_luck.tsv) | 6 | 幸的音证归栏与三处汉文定位。
[hard15_notes](hard15_notes.tsv) | 9 | 其余九个疑难字的词序与笔码。
[hard15_cases](hard15_cases.tsv) | 5 | 九字中五项宽取。
[hard15_controls](hard15_controls.tsv) | 45 | 省形和换件的同类例及词序。
[hard15_sound](hard15_sound.tsv) | 36 | 疑难字按笔码分界取声、韵调。
[lex15_notes](lex15_notes.tsv) | 30 | 余三十字的异写、反切及未取理由。
[lex15_codes](lex15_codes.tsv) | 7 | 七字补查第二十一笔。
[lex15_cases](lex15_cases.tsv) | 7 | 余三十字中的七项宽取。
[lex15_matches](lex15_matches.tsv) | 8 | 取自词伴和切字的各段。
[lex15_test](lex15_test.tsv) | 3 | 嵌入、省腹和词首接反切的全表对照。
[hand15](hand15.tsv) | 24 | 四份录文和二十个残片号面。
[hand15_at](hand15_at.tsv) | 43 | 目标字在录文中的行次和字次。
[hand15_diff](hand15_diff.tsv) | 22 | 碎金两录正文相异的二十二个位置。
[hand15_pieces](hand15_pieces.tsv) | 20 | 英藏残片所标范围与逐字对齐的位置。
[hand15_seal](hand15_seal.tsv) | 13 | 印背年款、姓名与疑伪例。
[hand15_sources](hand15_sources.tsv) | 5 | 五项输入的文件名、散列和出处。
[three15](three15.tsv) | 5 | 十三订谱限定三取和反向省写的试验。
[three15_parts](three15_parts.tsv) | 18 | 六个长形各段的可用出处和实例。
[three15_order](three15_order.tsv) | 5,989 | 十三订谱先写长形，短形另拼。
[three15_reverse](three15_reverse.tsv) | 5,989 | 十三订谱换一路先写长形，再直省三字。
[three15_peers](three15_peers.tsv) | 382 | 按同处增换同一件检出的全表字对。
[three15_count](three15_count.tsv) | 6 | 六种增换的同音同切比例。
[nucleus15](nucleus15.tsv) | 10 | 十三订起点逐级改作形段。
[nucleus15_seed](nucleus15_seed.tsv) | 644 | 固定六百四十四个出处的给法。
[nucleus15_test](nucleus15_test.tsv) | 3,719 | 逐出处撤整试段，记录能否写回。
[nucleus15_bound](nucleus15_bound.tsv) | 69 | 更换起字后仍不能全改局部的组。
[nucleus15_order](nucleus15_order.tsv) | 5,989 | 十三订谱七十整字与五百七十四段的推导。
[gate15](gate15.tsv) | 5,989 | 十四订谱逐字起点、牵连与直接依赖。
[gate15_proof](gate15_proof.tsv) | 191 | 自由起步的最小解实例与逐轮计数。
[gate15_all](gate15_all.tsv) | 4,136 | 逐项核查各最小解可免的关系。
[gate15_all_steps](gate15_all_steps.tsv) | 187 | 排除可免关系的各步。
[gate15_pairs](gate15_pairs.tsv) | 1,814 | 两订谱依赖关系的并集与先见顺逆。
[gate15_joint](gate15_joint.tsv) | 60 | 对前版六十项合禁重作检验。
[gate15_dated](gate15_dated.tsv) | 658 | 四组先见下的下限与取字。
[gate15_order](gate15_order.tsv) | 5,989 | 十四订谱按四组先见逐字推导。
[reduce15](reduce15.tsv) | 20 | 两处共缺、改段及撤案检验。
[reduce15_seed](reduce15_seed.tsv) | 643 | 固定六百四十三个出处的两种给法。
[reduce15_order](reduce15_order.tsv) | 5,989 | 六十八整字和五百七十五段的逐轮取法。
[reduce15_pairs](reduce15_pairs.tsv) | 553 | 所给段在他字中的音义联系。
[role15](role15.tsv) | 2,061 | 六百八十七件的分位统计。
[role15_at](role15_at.tsv) | 29 | 重点构件各字的反切、拟音与词号。
[date15](date15.tsv) | 6 | 四组、增纪年、预给十段和三取的下限。
[date15_proof](date15_proof.tsv) | 3,895 | 六种条件下的互不相交字组与取字。

### 复算第十五轮

沿用前版输入目录。新增五个文件及对应版本见 [来源说明](../NOTICE.md#十四订稿补记) 和 [散列表](hand15_sources.tsv)。从仓库根目录依次运行。核表脚本默认比对现存表，另加 `--write` 才写回。只需复核四百零九字的循环或重建网页，可直接运行 fifteenth.py 或 viewer.py，无须另备原文。viewer.py 会写出两份网页。

```shell
python scripts/rare15.py --inputs ../tangut-inputs
python scripts/hard15.py --inputs ../tangut-inputs
python scripts/lex15.py --inputs ../tangut-inputs
python scripts/fifteenth.py
python scripts/nucleus15.py --inputs ../tangut-inputs
python scripts/three15.py --inputs ../tangut-inputs
python scripts/hand15.py --inputs ../tangut-inputs
python scripts/gate15.py --inputs ../tangut-inputs
python scripts/reduce15.py --inputs ../tangut-inputs
python scripts/role15.py --inputs ../tangut-inputs
python scripts/date15.py --inputs ../tangut-inputs
python scripts/viewer.py
```

## 第十四轮

[逐字考按](https://mangooding.github.io/tangut-atlas/tables.html#fourteenth) · [幸的末件](https://mangooding.github.io/tangut-atlas/tables.html#tail14) · [回造](https://mangooding.github.io/tangut-atlas/tables.html#carry14_order) · [逆见](https://mangooding.github.io/tangut-atlas/tables.html#prior14_groups) · [十三订谱](https://mangooding.github.io/tangut-atlas/tables.html#gate14)

少、难、余三组互斥，分别为 8、14、37 字。前两组合称疑难 22 字。59 字从 thirteenth 的“待证”取出。每字有核查，13 字宽取，留取 0 字。供字按取用顺序连写，空格分隔不同试案。仍待证的 46 字中，26 字切口固定，11 字缺整段但能拼笔码，7 字供字固定，2 字有两处分界。原所缺是上轮在指定条件下的缺口。四栏次序沿用李、龚、三宅、克氏。

### 从读音到推演

- twins14 以全表只见于两个复合字的共同首件为准，用原分件，短字在前。按李栏拆分，余部含调。长字的九个身份换遍，读音相同也各算一次，分母 362,880。表内“至少实配”是达到或超过观察值的总次数，按检验类别重复列示。条件取自悟幸，不能把样本内排列比例当成幸字读音的置信度。tail14 对两种写法各查一次，均排除幸。空栏不计不同音。
- return14 固定十二订谱。先对 53 字的每一个连续局部检查能否写回本字。允许取其余最少起字的并集求可行范围，同时拿掉幸时不能预给悟。逐字可行还须同时成立。选段按件数，再按码位。用 <img src="../assets/type/17D05.png" width="29" height="28" align="absmiddle" alt="U+17D05">、<img src="../assets/type/17772.png" width="29" height="28" align="absmiddle" alt="U+17772"> 换下 <img src="../assets/type/18069.png" width="29" height="28" align="absmiddle" alt="U+18069">、<img src="../assets/type/17A05.png" width="29" height="28" align="absmiddle" alt="U+17A05">，五十三字中的四字留整字。回造前的片段和写回的整字只有一个来源身份。表中供者可能指该字交出的片段，须与“身份”“两段”同读。片段不能替代补案指名的供字。
- carry14 在十三订谱重做。carry14_order 是换两处后以 595 整字和 49 段起步的一例。零轮为先给，其后 6 轮各新增 3,196、1,414、537、190、44、13 字。carry14_test 按旧段查同音与二字词，去掉一方整形包含另一方的配对。同切取两字各条记录里相同的上下字。四套拟音有共同来源。
- gate14 兼收历轮试案。用 183 份可行例、必取组及相交限制定最少解地位。例号只标见证，不计全部解数。gate14_pairs 同列两版关系，取“十三订”为 1 的 1,813 行才是今谱。去传递余 1,390 对。旧 60 项合禁中 56 项仍须合禁，1 项单禁已失，3 项例一可免。gate14_all 仍沿用历史待考范围，gate14“待考”为本轮 59 字。
- gate14_order 是按瓜州、凉州碑、拜寺沟木牌和《掌中珠》四组先见计算的另一例，659 字先给，5,274 字连续取件，56 字依补案。先排阶段再排阶段内轮次。组内不定先后，四组未见的字可以早用。colophon14 单列加入 1188 年《同义》甲本题记的第五组试验，不把无年款的抄者署名编年。catalog14 按题名组筛查，catalog14_at 字位只计取入的西夏字和缺字符号。
- prior14 只在给定组别之前准许预用字形，表中最少数只计整字。以各字去首和去尾两段覆盖其全部连续真子段，仍按单一出处处理。每个版本各有 14 个逆见组，按甲归并。先见乙为一字或两字。“旧所需”指前版逐对试验的给法。十段甲和乙只改国字末件的来源。所有预用局部不计价，不能把 649 与 595 整字加 49 段视为同一问题。各行最少值由一份可行解与同数不交必取组夹定。

表名 | 行数 | 内容
--- | ---: | ---
[carry14](carry14.tsv) | 4 | 两种起字和两种留段的交叉检验
[carry14_four](carry14_four.tsv) | 4 | 仅给一段仍不能写回的四字
[carry14_order](carry14_order.tsv) | 5,989 | 十三订谱整字加形段逐轮推演
[carry14_roles](carry14_roles.tsv) | 53 | 旧段的四栏同音、反切及同词
[carry14_test](carry14_test.tsv) | 188 | 旧段逐对音义检验，已排除整形相含
[catalog14](catalog14.tsv) | 323 | 俄藏新目含写本标记的题名组
[catalog14_at](catalog14_at.tsv) | 160 | 所查各字在规范题名中的字序
[catalog14_diff](catalog14_diff.tsv) | 3 | 藏号6382的架号、题名与次字歧异
[colophon14](colophon14.tsv) | 4 | 《同义》题记对两版次序的影响
[colophon14_at](colophon14_at.tsv) | 18 | 纪年与抄者署名按字定位
[fourteenth](fourteenth.tsv) | 59 | 第十四轮逐字取法与留疑缘由
[fourteenth_cycles](fourteenth_cycles.tsv) | 3 | 组外推得、循环及各解共有先后
[fourteenth_keys](fourteenth_keys.tsv) | 48 | 四百零九字内部的最小起点选法
[fourteenth_order](fourteenth_order.tsv) | 409 | 四百零九字逐项给出供字与可达轮数
[gate14](gate14.tsv) | 5,989 | 十三订谱全表地位、依赖及三种起步
[gate14_all](gate14_all.tsv) | 4,171 | 单禁一字后的依赖与反例
[gate14_all_steps](gate14_all_steps.tsv) | 183 | 遍试起字的上下界合拢过程
[gate14_dated](gate14_dated.tsv) | 659 | 依四组首见的互不相交必取组
[gate14_joint](gate14_joint.tsv) | 60 | 原六十项合禁关系在今谱的去留
[gate14_order](gate14_order.tsv) | 5,989 | 依四组首见的全谱逐字次序
[gate14_pairs](gate14_pairs.tsv) | 1,821 | 新旧谱须经关系的并集与文献次序
[gate14_proof](gate14_proof.tsv) | 183 | 最少起字的可行例与轮次
[hard14_cases](hard14_cases.tsv) | 5 | 十四难字中的五项试案
[hard14_controls](hard14_controls.tsv) | 45 | 省件、换首及取法的参照字
[hard14_notes](hard14_notes.tsv) | 14 | 十四难字的音义证据与疑点
[lex14_cases](lex14_cases.tsv) | 7 | 余组七字及其可替换供字
[lex14_matches](lex14_matches.tsv) | 25 | 余组各切口的旁证和同形候选
[lex14_notes](lex14_notes.tsv) | 37 | 三十七字逐项取舍理由
[lex14_test](lex14_test.tsv) | 26 | 反切、同韵、同条及词伴的全体对照
[prior14](prior14.tsv) | 16 | 两订稿各八次预用形段的最小值
[prior14_groups](prior14_groups.tsv) | 28 | 十六对逆见按供者归组及受阻情况
[prior14_proof](prior14_proof.tsv) | 1,302 | 放开全部局部后两版分别必取的组
[rare14_bridge](rare14_bridge.tsv) | 2 | 同一处换两次可接的两对字
[rare14_cases](rare14_cases.tsv) | 1 | 虎字的省形假说与反证
[rare14_index](rare14_index.tsv) | 5 | 旧字典部首索引的音与空栏
[rare14_lde](rare14_lde.tsv) | 11 | 索氏音串与虎字同尾字的李音
[rare14_luck](rare14_luck.tsv) | 6 | 幸字的索引、异写与读音材料
[rare14_notes](rare14_notes.tsv) | 8 | 少证八字逐项考按
[rare14_steps](rare14_steps.tsv) | 8 | 虎字省形所用各步异写参照
[return14](return14.tsv) | 53 | 原五十三字的旧段与可写回的短段
[return14_order](return14_order.tsv) | 5,989 | 十二订谱重选局部后逐字回造
[return14_test](return14_test.tsv) | 334 | 各字所有连续真子段逐项检验
[tail14](tail14.tsv) | 94 | 两种幸字末件与悟的声、韵调对比
[tail14_count](tail14_count.tsv) | 2 | 两种末件分别统计可比字及余音数
[tail14_withhold](tail14_withhold.tsv) | 6 | 撤去幸字取法后整谱所缺
[twins14](twins14.tsv) | 35 | 首件只见于两字的全部对照
[twins14_count](twins14_count.tsv) | 4 | 依长短与短字末件分层
[twins14_shuffle](twins14_shuffle.tsv) | 30 | 九对字声、韵调、全音的重排分布
[twins14_sound](twins14_sound.tsv) | 7 | 悟、幸及相关字的读音与词号

### 复算第十四轮

从仓库根目录按下列次序运行，默认逐项核对，另加 `--write` 才改表。输入目录沿用旧版，原始文件及两份新增的俄藏目录提纲见 [NOTICE](../NOTICE.md#十三订稿补记) 和 [输入索引](../legacy/inputs.tsv)。只看结果可直接打开离线版。仅复核 409 字的顺推及重建查字页，可只运行 fourteenth.py 和 viewer.py，使用仓库随附的表。

```shell
python scripts/rare14.py --inputs ../tangut-inputs
python scripts/hard14.py --inputs ../tangut-inputs
python scripts/lex14.py --inputs ../tangut-inputs
python scripts/fourteenth.py
python scripts/twins14.py --inputs ../tangut-inputs
python scripts/return14.py --inputs ../tangut-inputs
python scripts/gate14.py --inputs ../tangut-inputs
python scripts/carry14.py --inputs ../tangut-inputs
python scripts/tail14.py --inputs ../tangut-inputs
python scripts/prior14.py --inputs ../tangut-inputs
python scripts/colophon14.py --inputs ../tangut-inputs
python scripts/catalog14.py --inputs ../tangut-inputs
python scripts/viewer.py
```

## 第十三轮

[77 字合表](https://mangooding.github.io/tangut-atlas/tables.html#thirteenth) · [幸的对译](https://mangooding.github.io/tangut-atlas/tables.html#rare13_luck) · [按先见试排](https://mangooding.github.io/tangut-atlas/tables.html#gate13_order) · [全谱](https://mangooding.github.io/tangut-atlas/tables.html#gate13)

少、难、余三组互不重叠，分别为 12、21、44 字。前两组共 33 个疑难字。77 字各有一条“核查”。18 项取法按形序连写供字，空格另起一式。四栏依次为李、龚、三宅、克氏。少证 12 字的试读不回填原拟音。用既有取法也可以拼字，举新案还须说明为什么取自这个字。留取 1、宽取 17 均属待验解释。

### 两个版本和两种先后

- bundle13、epoch13、permute13、witness13 的主试验固定用十一订稿。S 是该版例一，A 是能入至少一种最少解的字的并集。A 只供计算界限。替换后的形段各自只有一个来源身份，不能代为满足指名用字的条件。bundle13 的 12 行只改变三处选择。单换不足的证明见脚本中四次只添不撤的试验。
- epoch13_reverse 以甲为所须经的字，乙在文献先见。“组”对接 epoch13_blocks 中“十六对”的组号。其下限只要逐对禁各自的甲便成立。求上限时要求全部乙先于全部甲。完整四组依次用瓜州两处、凉州碑录、拜寺沟木牌开工日、《掌中珠》词和左注。epoch13_blocks 的“截止阶段”从 1 起算，空“指定字”表示无条件的必取组。组有指定字时，禁去各后组，即使组外其余各字全给也不能起出组中第一字。互不相交的组数给出下限。所取字表逐阶段可推通全谱，给出相等上限。
- “去左注”保留正文及俄影的夏词。“仅正文”只保留正文夏词。“撤珠”撤去全组。试读改变瓜州司名。预支只在相应字未开放时给形，开放时撤换为原字。permute13 每次重定跨组字的首见。碑、牌虽均可断代，取样量悬殊。
- gate13 兼收新案。gate13 与 gate13_pairs 的首见沿用上述四组。“最少解”地位由不交组和相交组限制、180 个可行例交叉验证。“例一轮次”不限文献顺序。gate13_order 为另一个受先见限制的最小解。每行先给字，或从已给的两字分别取连续段，或用一项已有补案。阶段与阶段内轮次合在一起排序。四组未见者可以在任何阶段使用，不表示该字见于当期史料。gate13_all 中“其中待考”沿用 gate11 的 117 字历史样本，gate13 的“待考”是 77 字。gate13_joint 只重验原 60 项。
- 三份《妙法莲华心经》属同一文本的不同抄本。witness13_at 只列本轮、逆见、原 53 字、十四组及专查字范围内的命中，字位从 1 起，只计入表字。天理本残缺不按俄本补齐。莫高窟另作图版试读。没有把抄件的出版年、入藏年或出土地当作写成年代。

表名 | 行数 | 内容
--- | ---: | ---
[bundle13](bundle13.tsv) | 12 | 五十三字同撤时三处换取的全部组合
[bundle13_joint](bundle13_joint.tsv) | 60 | 六十项合禁的两方最短片段
[bundle13_roots](bundle13_roots.tsv) | 53 | 五十三个片段逐一抽去后的牵连
[epoch13](epoch13.tsv) | 11 | 先见限制和预支片段的十一种条件
[epoch13_blocks](epoch13_blocks.tsv) | 1,329 | 十六对及四组先见的下限证明
[epoch13_order](epoch13_order.tsv) | 5,989 | 十一订稿依四组先见的逐字上限证明
[epoch13_reverse](epoch13_reverse.tsv) | 16 | 逆见逐对与十四个必取组
[gate13](gate13.tsv) | 5,989 | 十二订稿全部字的地位及三种起步
[gate13_all](gate13_all.tsv) | 4,078 | 不限先见时例一的单禁与可免例
[gate13_all_steps](gate13_all_steps.tsv) | 142 | 求全表须经关系的上下限
[gate13_dated](gate13_dated.tsv) | 663 | 十二订稿依先见的六百六十三个必取组
[gate13_joint](gate13_joint.tsv) | 60 | 原六十项在十二订稿下的去留
[gate13_order](gate13_order.tsv) | 5,989 | 依四组先见可行的一份完整推演
[gate13_pairs](gate13_pairs.tsv) | 1,776 | 十一、十二订稿须经关系的并集
[gate13_proof](gate13_proof.tsv) | 180 | 一百八十个最小解相对旧例一的增删
[hard13_cases](hard13_cases.tsv) | 7 | 疑难组七案
[hard13_notes](hard13_notes.tsv) | 21 | 疑难组二十一字考按
[hard13_pairs](hard13_pairs.tsv) | 133 | 同搭档取件命中项及本组全部例
[lex13_cases](lex13_cases.tsv) | 7 | 余组七案
[lex13_notes](lex13_notes.tsv) | 44 | 余组四十四字考按
[lex13_parallel](lex13_parallel.tsv) | 4 | 依两上和乙下分取的四例
[lex13_test](lex13_test.tsv) | 30 | 反切与同词取件比较
[permute13](permute13.tsv) | 24 | 四组材料全部换序
[rare13_cases](rare13_cases.tsv) | 4 | 少证四案
[rare13_cross](rare13_cross.tsv) | 69 | 两路换件逐字隐藏本音的对照
[rare13_luck](rare13_luck.tsv) | 15 | 幸的十个对照词和五句用例
[rare13_notes](rare13_notes.tsv) | 12 | 幸字三件与声母分布
[rare13_parts](rare13_parts.tsv) | 9 | 少证十二字考按
[rare13_sources](rare13_sources.tsv) | 5 | 汉字音义及西夏字异形出处
[sensitivity13](sensitivity13.tsv) | 10 | 尾、梁、幸等试案的收撤
[thirteenth](thirteenth.tsv) | 77 | 七十七字试案与逐字复核
[thirteenth_cycles](thirteenth_cycles.tsv) | 3 | 新旧案的循环和共有先后
[thirteenth_keys](thirteenth_keys.tsv) | 48 | 三种条件各十六个起点组合
[thirteenth_order](thirteenth_order.tsv) | 409 | 四百零九字逐案顺推轮次
[witness13](witness13.tsv) | 4 | 四份写本转录出处及命中
[witness13_at](witness13_at.tsv) | 21 | 写本所见选字的位置
[witness13_dunhuang](witness13_dunhuang.tsv) | 2 | 第六十五窟图十的两种试读
[witness13_omit](witness13_omit.tsv) | 15 | 预支十五形后每次撤回一种
[witness13_roles](witness13_roles.tsv) | 14 | 十四组形音义与新谱地位

### 复核本轮

从仓库根目录运行。脚本默认与已发表的 TSV 逐项核对，另加 `--write` 才改写。沿用此前的输入目录和原表。四份新增转录按 [witness13](witness13.tsv) 的链接从指定提交取原始文本，以“本地文件”栏命名，置于输入目录。散列为 UTF-8 去 BOM、统一 LF、去首尾空白后的 SHA-256。只做全谱、时序或读表，可略过写本脚本。外部原始资料的授权及取得办法见 [NOTICE](../NOTICE.md) 与 [输入索引](../legacy/inputs.tsv)。

```shell
python scripts/rare13.py --inputs ../tangut-inputs
python scripts/hard13.py --inputs ../tangut-inputs
python scripts/lex13.py --inputs ../tangut-inputs
python scripts/thirteenth.py
python scripts/epoch13.py --inputs ../tangut-inputs
python scripts/bundle13.py --inputs ../tangut-inputs
python scripts/gate13.py --inputs ../tangut-inputs
python scripts/permute13.py --inputs ../tangut-inputs
python scripts/sensitivity13.py --inputs ../tangut-inputs
python scripts/witness13.py --inputs ../tangut-inputs
python scripts/viewer.py
```

## 第十二轮

[95 字逐字考按](https://mangooding.github.io/tangut-atlas/tables.html#twelfth) · [逆见十六对](https://mangooding.github.io/tangut-atlas/tables.html#contrary12) · [七十二字](https://mangooding.github.io/tangut-atlas/tables.html#twig12_roots) · [合禁](https://mangooding.github.io/tangut-atlas/tables.html#joint12) · [全表](https://mangooding.github.io/tangut-atlas/tables.html#gate12)

第十二轮以十订稿的 95 字为固定样本。twelfth 的少、难、余各 15、26、54 字。疑难组为前两类合计 41 字。先查“核查”及“限制”，按“依表”回到各案。十八个试案分留取 2、宽取 16，未列为定论。幸字 U+184E7 只记省笔后可拼形，仍保留“待证”。四栏次序为李、龚、三宅、克氏。词序、碑段、字位沿用前版编号。

### 如何复查先后

- contrary12 按甲在推导中为乙所须、乙在四组中却早见列出各对。四组第一见指所取范围内的最先一组。“失段异形”只列该形不含所试字串的情形。去传递删去可以经另一字说明的关系。
- twig12 以十订稿 654 字为最小起点。禁用甲，另准许一段甲的形体像一个无名供字那样使用。连续取件时可取该段内部，取两段仍须两个来源。点名取甲的补案不能代用。“全形”含甲本来只有一件者。“字名”表示给出整形仍不能恢复。每条最短段在全部可能起字并集上检验下限，同时附实际可行的证例号。后者按 gate11_proof 编号。
- gate12 及 joint12 兼收新案，最少给 650 字。gate12_proof 中“另删”按第十轮调整后的起字基准累计列九字，较上一版新删四字。第 1 例及换取规则见 gate12_change，旧例的来源可查 gate11.py 与 seed_blocks。gate12_all 中的“其中待考”沿用 117 字历史分组。
- joint12 的每一组是两个各自可免、同时禁用却再也不能得到目标的字。例一所经含间接供字。先从一条来路选一字，再从避开它的一条来路选另一字，逐一检验所有可能组合。证明所需的 988 项按“禁两字、目标”去重。不能绕过的 60 项在所有容许起点的并集上仍失，其余均附可绕过的例号。“尚未定”列本轮全空。空白不表示没有三字以上的限制。
- lock12 将首见于后组的字全禁，四组均未见的字仍可用。“仅正文”特指不取左注也不补俄影夏词。lock12_six 中“直接给”容许额外起字，“仅解禁”仍须按原法推得或本来能作起字。ink12 的序号循魏安列举次序，“名”“职”分别在署名及其职称内计位，括补与疑字不入统计。四契暂排于珠序年之前或之后，国图经尾不参加年代比较。

表名 | 行数 | 内容
--- | ---: | ---
[contrary12](contrary12.tsv) | 16 | 逆见十六对的字位、四栏、切语与异形
[contrary12_count](contrary12_count.tsv) | 10 | 顺逆两组各栏可比数与同音数
[contrary12_groups](contrary12_groups.tsv) | 14 | 逆见按共字合并为十四组
[gate12](gate12.tsv) | 5,989 | 十一订全表地位、依赖和三种起步的轮次
[gate12_all](gate12_all.tsv) | 4,049 | 例一单禁所得各对及首个可免例
[gate12_all_steps](gate12_all_steps.tsv) | 141 | 上下限逐次合拢
[gate12_change](gate12_change.tsv) | 21 | 两相交组的二十一种换位
[gate12_pairs](gate12_pairs.tsv) | 1,700 | 两版须经关系的并集与先见
[gate12_proof](gate12_proof.tsv) | 179 | 一百七十九例推导计数
[hard12_cases](hard12_cases.tsv) | 5 | 疑难非少证五案
[hard12_control](hard12_control.tsv) | 4 | 夜晚、洗涤的反向对照
[hard12_cut](hard12_cut.tsv) | 99 | 同译换词与另一首字切字取形
[hard12_field](hard12_field.tsv) | 10 | 同位增笔及竞争例
[hard12_notes](hard12_notes.tsv) | 26 | 疑难非少证二十六字
[hard12_twins](hard12_twins.tsv) | 57 | 前后均能换位的五十七对
[ink12](ink12.tsv) | 56 | 花押上字、契尾、年款与写经题名定位
[ink12_count](ink12_count.tsv) | 6 | 按藏号分计字次及字种
[ink12_test](ink12_test.tsv) | 8 | 纳入署文与四契后的先见变化
[joint12](joint12.tsv) | 112 | 一百一十二字的单禁与合禁
[joint12_proof](joint12_proof.tsv) | 273 | 例一来路与避开一字后的另一来路
[joint12_test](joint12_test.tsv) | 988 | 合禁九百八十八项与反例号
[lex12_cases](lex12_cases.tsv) | 10 | 余组十案的取法与限制
[lex12_codes](lex12_codes.tsv) | 2 | 拟位、今码错位复核
[lex12_notes](lex12_notes.tsv) | 54 | 余组五十四字逐项考按
[lex12_test](lex12_test.tsv) | 21 | 各条筛选条件的全表检验
[lock12](lock12.tsv) | 24 | 两版迟见字合禁与四种取样
[lock12_family](lock12_family.tsv) | 13 | 共同末两件的十三个字
[lock12_six](lock12_six.tsv) | 12 | 逐一解除禁令与直接补字的差异
[roots12](roots12.tsv) | 14 | 表意、表音与共件十四例
[roots12_order](roots12_order.tsv) | 30 | 逐案不变的先后对照全表
[spot12_cases](spot12_cases.tsv) | 3 | 少证组三案
[spot12_cross](spot12_cross.tsv) | 5 | 隔件另成全字的五个字
[spot12_cuts](spot12_cuts.tsv) | 11 | 幸字依笔码逐处试分
[spot12_drop](spot12_drop.tsv) | 6 | 末缩一笔后接六码的全表对照
[spot12_meet](spot12_meet.tsv) | 14 | 悟及供末字的同词与共现
[spot12_notes](spot12_notes.tsv) | 15 | 少证组十五字的笔形和证据缺口
[spot12_pdf](spot12_pdf.tsv) | 7 | N4522 另按拟位重算省笔
[spot12_pdfcuts](spot12_pdfcuts.tsv) | 11 | N4522 幸字前后可供字数
[spot12_swap](spot12_swap.tsv) | 4 | 外件保留、内件更换的对照
[twelfth](twelfth.tsv) | 95 | 第十二轮九十五字逐条考按
[twelfth_cycles](twelfth_cycles.tsv) | 3 | 三组逐案推导与循环
[twelfth_keys](twelfth_keys.tsv) | 48 | 各组起点组合和轮次
[twelfth_order](twelfth_order.tsv) | 409 | 四百零九字的逐案次序
[twig12](twig12.tsv) | 1,687 | 十订各对可恢复的最短段
[twig12_count](twig12_count.tsv) | 5 | 分范围计恢复局部与全形的对数
[twig12_proof](twig12_proof.tsv) | 1,656 | 各最短段能恢复的实际起字例号
[twig12_roots](twig12_roots.tsv) | 72 | 七十二字各自恢复所牵连全组的条件

### 第十二轮复算

在[第十一轮](#第十一轮)输入之外，另存 [West 花押例录](https://www.babelstone.co.uk/Tangut/Huaya.html)原始网页为 `ink12.html`。提案对照另需 [N4522](https://www.unicode.org/wg2/docs/n4522.pdf) 存为 `n4522.pdf` 和 pypdf。下列程序默认重算后逐行核对，加 `--write` 才写入。可先不加 `--proposal` 跳过 spot12_pdf 和 spot12_pdfcuts 两张另校表。形段核对与用例定位不能代替人工校勘。

```sh
python scripts/spot12.py --inputs ../tangut-inputs --proposal
python scripts/hard12.py --inputs ../tangut-inputs
python scripts/lex12.py --inputs ../tangut-inputs
python scripts/twelfth.py
python scripts/gate12.py --inputs ../tangut-inputs
python scripts/twig12.py --inputs ../tangut-inputs
python scripts/contrary12.py --inputs ../tangut-inputs
python scripts/ink12.py --inputs ../tangut-inputs
python scripts/lock12.py --inputs ../tangut-inputs
python scripts/joint12.py --inputs ../tangut-inputs
python scripts/roots12.py
python scripts/viewer.py
```

## 第十一轮

[查 117 字](https://mangooding.github.io/tangut-atlas/tables.html#eleventh) · [四处缺口所在的笔形表](https://mangooding.github.io/tangut-atlas/tables.html#gap11_scan) · [初文举例](https://mangooding.github.io/tangut-atlas/tables.html#origins11) · [禁字结果](https://mangooding.github.io/tangut-atlas/tables.html#gate11) · [瓜州两读](https://mangooding.github.io/tangut-atlas/tables.html#gua11_sound)

在 eleventh 中按“分组”查“少”即得 17 字，与“难”30 字合为 47 字。按“原所缺”查“笔码仍缺”可看四处原缺口。能分两段的 94 字分列 hard11_notes、lex11_scan，其余 23 字见 gap11_scan。四栏齐缺仍保留空值标记。“留取”“宽取”都属试案。按字计新增 5、17 案，待证 95 字。多种取法以空格隔开。

在 gate11 中，“必给”包括没有取法的 339 字与另 37 字。“不用”指不在任何最小起字集合中。以每种最小解为起点，禁去甲且不准中途补入，若均推不出乙，记乙须经甲。近前、近后已除传递可得的关系。gua11_path 只从 339 字起推，轮次空白表示未得。此处的拼形与逐案考订条件不同，故字已有形段路径仍可待证。gua11_compare 只列两端分组有别者，完整分母见 gua11_test。英藏写本与方塔尾题不参加四组排序。

表名 | 行数 | 内容
--- | ---: | ---
[eleventh](eleventh.tsv) | 117 | 第十一轮 117 字逐字考按，含 17 字少证组
[eleventh_cycles](eleventh_cycles.tsv) | 5 | 逐案条件下的循环和各次最少解
[eleventh_keys](eleventh_keys.tsv) | 80 | 各组补给字与逐轮计数
[eleventh_order](eleventh_order.tsv) | 409 | 409 字按各组取法分别推导
[gap11_cases](gap11_cases.tsv) | 5 | 五项笔码或分件试案
[gap11_control](gap11_control.tsv) | 12 | 同框、换列、换词等条件的全表对照
[gap11_lower](gap11_lower.tsv) | 324 | 上下分层并交叉取下件的检验
[gap11_scan](gap11_scan.tsv) | 23 | 23 字拟位、字典号和笔码复核
[gap11_window](gap11_window.tsv) | 1 | 帝敕一例的词伴与连文次序
[gate11](gate11.tsv) | 5,989 | 全表必给、可换、无式及必经关系
[gate11_change](gate11_change.tsv) | 21 | 两组换取的二十一种可行组合
[gate11_new](gate11_new.tsv) | 4,040 | 十订例一禁字关系与首个反例号
[gate11_new_steps](gate11_new_steps.tsv) | 141 | 十订上限逐例缩小的过程
[gate11_old](gate11_old.tsv) | 4,025 | 九订例一禁字关系与首个反例号
[gate11_old_steps](gate11_old_steps.tsv) | 121 | 九订上限逐例缩小的过程
[gate11_pairs](gate11_pairs.tsv) | 1,755 | 两版须经关系并集及去传递前后
[gate11_proof](gate11_proof.tsv) | 179 | 一百七十九个最小解的逐轮复算
[gua11_chains](gua11_chains.tsv) | 1,232 | 按终字列出最长必经路线
[gua11_compare](gua11_compare.tsv) | 105 | 两种司名下分组有别的各对
[gua11_heads](gua11_heads.tsv) | 7 | 三字以上共首共切的七段
[gua11_path](gua11_path.tsv) | 5,989 | 单从 339 字起步，每轮各取一条路径
[gua11_sound](gua11_sound.tsv) | 4 | 监军司异读与四个同切字的字序
[gua11_start](gua11_start.tsv) | 6 | 瓜州十二字在不同起点下的推导
[gua11_test](gua11_test.tsv) | 12 | 司名、左注和整书取舍对先见的影响
[hard11_adjacent](hard11_adjacent.tsv) | 32 | 疑难字的供字相邻检验
[hard11_cases](hard11_cases.tsv) | 5 | 五项疑难字试案
[hard11_control](hard11_control.tsv) | 2 | 同释、合形与词序对照
[hard11_notes](hard11_notes.tsv) | 34 | 能分两段的三十四个疑难字
[hard11_paths](hard11_paths.tsv) | 112 | 词序、取件次序与引文位置
[hard11_rare](hard11_rare.tsv) | 8 | 分段可合的八个少证字补按
[hard11_variant](hard11_variant.tsv) | 2 | 两个单源异写候选和换件位置
[lex11_cases](lex11_cases.tsv) | 12 | 余组十二项取件试案
[lex11_paths](lex11_paths.tsv) | 27 | 词例、切口与取件路径
[lex11_scan](lex11_scan.tsv) | 60 | 余组六十字的形音检验
[lex11_test](lex11_test.tsv) | 12 | 改变条件后的命中与对照
[loss11](loss11.tsv) | 344 | 逐禁原 344 字的影响
[loss11_back](loss11_back.tsv) | 5,989 | 按所考字反查旧法禁用的影响
[loss11_sets](loss11_sets.tsv) | 4 | 四种给字方式下的禁字数
[ms11](ms11.tsv) | 297 | 英藏字位、草书图数及方塔尾行
[ms11_compare](ms11_compare.tsv) | 3 | 单件字与含件字的藏文对音比较
[ms11_counts](ms11_counts.tsv) | 5 | 英藏五号分别计数
[ms11_root](ms11_root.tsv) | 27 | 原无式字的二十七个对音字位
[origins11](origins11.tsv) | 11 | 表意、表音与共用构件十一组
[origins11_early](origins11_early.tsv) | 44 | 瓜州或碑录先见的无式字
[origins11_order](origins11_order.tsv) | 26 | 逐案不变次序在全表的存废
[xing11_hits](xing11_hits.tsv) | 161 | 三字连文合形的所在与取序
[xing11_scan](xing11_scan.tsv) | 12 | 三字正倒取形与不同范围对比
[xing11_switch](xing11_switch.tsv) | 2 | 暂许幸字异写时两套起字的对照

### 第十一轮复算

沿用[第十轮](#第十轮)输入。把魏安网站 [Tangut 目录](https://www.babelstone.co.uk/Tangut/TangutTibetan.html)下的 Or_12380_1842.html、Or_12380_3495.html、Or_12380_3909.html、Or_12380_3910.html、Or_12380_3911.html 以及 [CursiveExamples.html](https://www.babelstone.co.uk/Tangut/CursiveExamples.html) 的原始响应分别存到同一输入目录，文件名前加 `ms11_`。哈希校验值见 [ms11.py](../scripts/ms11.py)。人工释读、笔码校补和引例见程序与[资料说明](../NOTICE.md#十订稿)。

在仓库根目录依次运行以下命令，默认重算并与已发布的表逐项比较。重建请依序加 `--write`。gate11 对两版分别缩小上限，耗时较长。

```sh
python scripts/gap11.py --inputs ../tangut-inputs
python scripts/hard11.py --inputs ../tangut-inputs
python scripts/lex11.py --inputs ../tangut-inputs
python scripts/eleventh.py
python scripts/loss11.py --inputs ../tangut-inputs
python scripts/ms11.py --inputs ../tangut-inputs
python scripts/gate11.py --inputs ../tangut-inputs
python scripts/gua11.py --inputs ../tangut-inputs
python scripts/xing11.py --inputs ../tangut-inputs
python scripts/origins11.py
python scripts/viewer.py
```

## 第十轮

[137 字逐项读](https://mangooding.github.io/tangut-atlas/tables.html#tenth) · [19 字考按](https://mangooding.github.io/tangut-atlas/tables.html#rare10_notes) · [瓜州残片](https://mangooding.github.io/tangut-atlas/tables.html#early10_gua) · [四组位置](https://mangooding.github.io/tangut-atlas/tables.html#early10) · [逐次替换](https://mangooding.github.io/tangut-atlas/tables.html#tenth_swaps)

沿用第九轮尚无试案的 137 字。108 字可按连续段分拼，另 29 字须查别法。两组各得 14、6 案。疑难 52 字得 5 案，其中少证 19 字得 2 案。下表行数按各表所列对象计，同一字的多种取法不能相加。所有试案均为研究判断。复算验证所引条件及据此推出的结果，无法代替校勘。

表名 | 行数 | 内容
--- | ---: | ---
[tenth](tenth.tsv) | 137 | 第十轮逐字考按，含无案字及限制
[link10_scan](link10_scan.tsv) | 108 | 连续段、反切、拟音、两起字和转释
[link10_control](link10_control.tsv) | 90 | 直连及转释与原对照核
[link10_routes](link10_routes.tsv) | 14 | 词伴、释语与中间字的参照
[link10_tied](link10_tied.tsv) | 15 | 必含供字与另一段的音形关系
[link10_cases](link10_cases.tsv) | 8 | 转释等途径所取八案
[rare10_notes](rare10_notes.tsv) | 19 | 少证字的提案页、形段与考按
[rare10_pairs](rare10_pairs.tsv) | 57 | 供字逐栏同读的可拼对
[rare10_tail](rare10_tail.tsv) | 18 | 两供字末件相合的全表对照
[rare10_variant](rare10_variant.tsv) | 1 | 近形与同音异写参照
[rare10_index](rare10_index.tsv) | 8 | 魏安校录旧号与韵表参照
[rare10_cases](rare10_cases.tsv) | 2 | 少证两字的歧解
[shape10_scan](shape10_scan.tsv) | 29 | 笔码、异形、同切字及处置
[shape10_cases](shape10_cases.tsv) | 6 | 改从省形、换件或合笔所拟六案
[shape10_control](shape10_control.tsv) | 8 | 求雨与金银锭正倒序比较
[shape10_gold](shape10_gold.tsv) | 16 | 两切下字均合的记录对
[cross10_cases](cross10_cases.tsv) | 2 | 释语或词伴与独供同韵案
[cross10_paths](cross10_paths.tsv) | 489 | 两向所试取法与供字
[cross10_control](cross10_control.tsv) | 36 | 反向、同调及排除全形前后
[follow10_cases](follow10_cases.tsv) | 2 | 急速与木檻两案
[follow10_bucket](follow10_bucket.tsv) | 25 | 由同首词转查汉译末字
[follow10_chain](follow10_chain.tsv) | 26 | 同词兼入释与再转一条释文
[follow10_gloss](follow10_gloss.tsv) | 27 | 同译词相应字各有共件
[follow10_mutual](follow10_mutual.tsv) | 853 | 四字共件、译末及互释
[tenth_order](tenth_order.tsv) | 409 | 只据各案，从组外起步的轮次
[tenth_cycles](tenth_cycles.tsv) | 4 | 另给全部无案字后的互待及条件
[tenth_keys](tenth_keys.tsv) | 112 | 四种条件下的局部最少起字
[tenth_proof](tenth_proof.tsv) | 159 | 旧 E 法各例删六字后的逐轮新得
[tenth_subsets](tenth_subsets.tsv) | 64 | 六项新法逐项取舍的最小值
[tenth_swaps](tenth_swaps.tsv) | 39 | 限最小解必给的各字，替换后各轮所得
[early10](early10.tsv) | 5989 | 司名、残款、碑段、木牌、掌中珠及起字推导
[early10_sources](early10_sources.tsv) | 4 | 各材料分别计字，尚未去重
[early10_basis](early10_basis.tsv) | 10 | 试论表意、表音及部件的用途与限制
[early10_parts](early10_parts.tsv) | 687 | 各件在起字及选取材料中分布
[early10_reach](early10_reach.tsv) | 5 | 由三类起字各自可得的范围
[early10_gua](early10_gua.tsv) | 9 | 瓜州所缺三字分组及三套补法
[early10_cost](early10_cost.tsv) | 4 | 累计已见各字全给时的确切补数
[early10_blocks](early10_blocks.tsv) | 2095 | 每种已见条件下还须另给的字与组
[early10_pairs](early10_pairs.tsv) | 10827 | 供字与本字的初见组逐一对照
[early10_sensitivity](early10_sensitivity.tsv) | 12 | 去左注及去掌中珠的对照

表中“瓜、碑、牌、珠”限于论文第 100 页所列取样。瓜、牌按录文从一数起，瓜州两片分计，牌只用开工日期。碑按录文分段。《掌中珠》列正文、俄影各自的夏词和左注位号。“先见”指所取各组中的最早一组。同组内部不分先后。空栏不代表当时没有这个字。“原389轮次”从五法必给的 389 字起，沿用表 96 E 法。“新383轮次”从兼收新案时所有最小解共有的 383 字起。起字记 0，未能推出留空。两项均允许在全表另找供字。tenth_order 则只走逐字试案所列途径。列法的区别见论文第 108 至 110 页。

### 复算第十轮

仅用公开附表即可运行 `python scripts/tenth.py` 核查分组及局部次序，`python scripts/roles10.py` 核查各组书证的取舍。全套复算沿用[第九轮](#第九轮)输入及 DuckDB。另将 [West 的校录索引](https://www.babelstone.co.uk/Tangut/XHZD_Index.html)原始响应存作 `few11xh.html`，所用文件 SHA-256 为 `1b1bd0bade74c1ebfc282c5fc832c3df0a23fc5623ff5d1276197072752f261a`。网站更新可致校验不符。异写表仍用 `few11var.html`。瓜州、木牌的短录文及引据见 [early10.py](../scripts/early10.py) 与[资料说明](../NOTICE.md#九订稿)。

```sh
python scripts/link10.py --inputs ../tangut-inputs
python scripts/rare10.py --inputs ../tangut-inputs
python scripts/shape10.py --inputs ../tangut-inputs
python scripts/cross10.py --inputs ../tangut-inputs
python scripts/follow10.py --inputs ../tangut-inputs
python scripts/tenth.py --inputs ../tangut-inputs
python scripts/early10.py --inputs ../tangut-inputs
python scripts/roles10.py
python scripts/viewer.py
```

前八条默认逐表比对，重建时按次序各加 `--write`。最后一条直接更新网页。全表最小值的证明以前版 E 法的 665 下限和 159 套列法为前提，原证明可用下节 minimum.py 及 find_minimum.py 独立重查。若把异写、义近视为同一字，或另许分笔方式，须重算下限。

## 第九轮

[171 字逐项读](https://mangooding.github.io/tangut-atlas/tables.html#ninth) · [按来源重排 409 字](https://mangooding.github.io/tangut-atlas/tables.html#ninth_order) · [全部条件下的先后](https://mangooding.github.io/tangut-atlas/tables.html#ninth_required)

自 eighth 中“途径”空白者起。122 字原本能由两个异字各取连续一段拼全，另 49 字不合。两组各列 14、20 案。前者在字书、音系和词例中择据，后者重查笔码、省件和释语。两字取件 32 案，三字取件 2 案。62 个疑难字得 10 案，内含 22 个少证字所得 3 案。原 409 字累计有案 272 字，余 137 字含疑难 52 字、少证 19 字。资料传承、独立书证和推想详见[第八十至九十九节](../paper/tangut.pdf#page=80)。

**复算分组。** 先留 15 案，再加入宽取 19 案。后者含少证三案，词义须多经一层推断的失、杂种、带三案，另有 11 案须试改笔、省笔、跨件切分等，以及含虚字的呼犊声与左件来源较弱的嘴。逐字分组是编者选择，用来检验结果对这些选择是否敏感。两组都只是构形假说。单源异形已能解释的情况在限制栏列明。未拟字保留所有逐字检索，不增补原书音义。

| 表 | 行数 | 内容 |
| --- | ---: | --- |
| [ninth](ninth.tsv) | 171 | 总表，含全形、四栏、原类、复算组、主案与待考依据 |
| [motives_audit](motives_audit.tsv) | 122 | 连续拼形的 126,565 式按字汇计。反切、释语、同词位、换序各自列数 |
| [motives_cases](motives_cases.tsv) | 11 | 以词义与词伴选出的双源试案。另三案在 minor9_cases |
| [motives_permute](motives_permute.tsv) | 48 | 双字词中两字用件及重数相同而次序不同，顺倒归一 |
| [motives_near](motives_near.tsv) | 13 | 可拼组内少证字的笔码近邻与换序词对 |
| [minor9_notes](minor9_notes.tsv) | 22 | 每个少证字的提案来源、对应页、同框换件及考按 |
| [minor9_cases](minor9_cases.tsv) | 3 | 同切拼合后换件、同左及菜名换位三案 |
| [minor9_controls](minor9_controls.tsv) | 5 | 少证字的同类检索范围、分母和限制 |
| [minor9_cross](minor9_cross.tsv) | 10 | 四栏及切语相同的三字依位置拼合，逐切列出 |
| [minor9_neighbors](minor9_neighbors.tsv) | 4 | 单源近形、同号与同码异构的反证 |
| [redivide_scan](redivide_scan.tsv) | 49 | 原构件序不能拼全者的笔码来源及切分统计 |
| [redivide_cases](redivide_cases.tsv) | 17 | 笔段重分试案。前后段是目标索引，实际切口以码和取位为准 |
| [redivide_choices](redivide_choices.tsv) | 146 | 词例切音及其他条件下的笔段备选。一码有异的也列原码 |
| [redivide_comparison](redivide_comparison.tsv) | 9 | 以 5,920 字与 49 字分别核对每种条件 |
| [redivide_omit](redivide_omit.tsv) | 5 | 省内件、取完整件或跨件的对照，包括未采用的解法 |
| [indica_replace](indica_replace.tsv) | 1107 | 末件换入 <img src="../assets/type/18A3C.png" width="29" height="28" align="absmiddle" alt="U+18A3C"> 后有对应字的词及汉释有梵的对照词 |
| [indica_lines](indica_lines.tsv) | 47 | 大悲陀罗尼对读 46 行与题尾一行。括内拟补另计 |
| [indica_sounds](indica_sounds.tsv) | 9 | 四组字音对读，区分明载与承用切语 |
| [indica_frames](indica_frames.tsv) | 16 | 《文海宝韵》释语中三字各供一件，起位从释词标记后第一字算起 |
| [indica_controls](indica_controls.tsv) | 12 | 按六种条件比较三件字本条命中与全体配对 |
| [indica_endpoints](indica_endpoints.tsv) | 8 | 八种首末取法与同首件、同外层结构组内的互换期望 |
| [indica_three](indica_three.tsv) | 2 | 犊之呼、根下二。三供字须同时给定 |
| [indica_drop](indica_drop.tsv) | 7 | 互相入释的三件字中一方去中件，另一方保留首尾 |
| [indica_cases](indica_cases.tsv) | 1 | 嘴、尖互释及省中双源试案 |
| [indica_compete](indica_compete.tsv) | 10 | 六对所取形段在 5,989 字中的竞争者，排除后字自身 |
| [ninth_order](ninth_order.tsv) | 409 | 主列逐字先后及各套供字，先给未拟与只给组外分列 |
| [ninth_bypass](ninth_bypass.tsv) | 43 | 上溯一级检验，可直取、跨界、自指或间接关系 |
| [ninth_modes](ninth_modes.tsv) | 32 | 五项条件各自取舍。编号 15、31 的差异仅在直取 |
| [ninth_keys](ninth_keys.tsv) | 3456 | 按条件编号列出全部最小起点及再排层数 |
| [ninth_required](ninth_required.tsv) | 34 | 各种组合下出现过的先后关系及逐条件编码 |
| [ninth_locations](ninth_locations.tsv) | 115 | 新案、参照字、六对先后在凉州碑和《掌中珠》的位置，空栏表示该栏未检得 |
| [ninth_dates](ninth_dates.tsv) | 7 | 只给碑、珠实际见字的重算，逐层新增不含起始字 |
| [ninth_gaps](ninth_gaps.tsv) | 137 | 未立案字的可行切位、必含字、全表缺段和笔码旁证 |
| [ninth_fixed](ninth_fixed.tsv) | 636 | 两段取件时有必含供字的全部字头，含循环及与六对的比照 |
| [ninth_control](ninth_control.tsv) | 90 | 以原录供字检验连续段必含字 |
| [seed_blocks](seed_blocks.tsv) | 3785 | 五种取法的下限分组、交叠组及各套起字的选择 |
| [seed_modes](seed_modes.tsv) | 614 | 五种取法逐套列起字数及每轮新增 |
| [seed_order](seed_order.tsv) | 5989 | A 法例一的逐字取件次序与切口，另列全部最小解中地位 |
| [seed_status](seed_status.tsv) | 5989 | A 至 E 各法在所有最小解上的判断及五法交集 |

“同位同译”只要求同词位替换及汉译字符串相同。释义出自同一底本的转录不另计独立证据。三件字试验以释文条为单位，允许同一字头的不同条分别入样。固定字头、释文各一条，不论其中有多少相合的窗口都只计一格。各取位规则下，全体可合格数除以条数即任意交换字头时的期望命中条数。按类互换时先逐类相除再相加。检索规则由观察得来，未作独立样本检验。

**先后关系。** 模式编号由五个开关相加。共尾记 1，刀条记 2，同音记 4，宽取记 8，直取记 16。15 是逐字表采用的主列，31 另许越过中间字。直取仅允许从前字已记载的某一来源所实际供给的完整形段中截取，来源不能是后字本身。它检验形体上是否必经前字，不承诺替代解释在音义上同样可取。

每种方案中必须同时有该案的全部供字。先只给 409 字以外的字，按整轮并行排层。另一次再给未拟字，找能解除其余循环的全部最小起点组合。对每种组合，轮流扣留一个字，包括本来先给的字，然后求其余字可达的最小闭包。因扣留甲而不能取得乙才计甲须先于乙。每组条件编号对应的最小解数见 ninth_modes。四组各有 864 条，ninth_required 末四列依编号 0–7、8–15、16–23、24–31 分别累计。32 位编码从左至右对应 0 至 31，1 表示在该条件的每组最小解下均须在先。这些数字没有给各解释赋予历史概率。

### 全表最少起字

论文第 94 至 98 页。这里把 5,989 字全部计入成本。第九轮的 409 字局部试验可以预先使用组外字，两者的起始条件不同。依 inventory 的“纳入”范围，沿用 scripts/extend.py 中四处校形。只读末端构件序，跨结构边界也能取段。连续段可以等于供字全形，不能取空段，前后两字须不同。每轮只用前几轮已有的字。

- A 只许各取一段。B、C 在 A 的基础上分别加本轮留取 15 字、全部新案 34 字。D 加旧案 237 字。E 合收新旧 271 字。旧案 <img src="../assets/type/17DCA.png" width="29" height="28" align="absmiddle" alt="U+17DCA"> 的两式均需表外字，五法都不采用。按 ninth_order 的据表栏分开同一字的不同来源组合，任一组合供字齐备即准采用。新旧拟案是否符合文本须另校，复算只检查其给定的依赖关系。
- seed_blocks 中 S 为单字，B 为不相交的多字组，O 为交叠组。检验每一组时，对组中每个字的每个切口，在组外分别找两段的供字。若两边都有字且并集至少二字，就能从外取得，整组即失效。另加的取件式若有一式可全由组外取得，也失效。通过的组至少要给一字，否则组内无从产生第一个字。S、B 跨组不重叠，数两类组即得下限。O 不计入下限。
- 在同一模式的每条 S、B 记录中，取“选择”栏的第 k 个 Unicode 字符，即组成该模式第 k 套起字。第 k 套各轮新增见 seed_modes。A 法第一套逐字列在 seed_order。例一的前供字、后供字各取一段，切位从 1 起，按目标构件数计。所列供字只是可行的一个选择。下限恰能排全表，故为最少数。
- 达到下限时绝无多余位置，S、B 每组恰取一字，组外不能取。某 O 组若只剩某一个 S 或 B 组仍可供选择，便把该组可选范围缩至交集。迭代至不再变化。所附各套起字的并集恰好等于尚能入选的全部字，交集恰好等于缩至单字的各组所定的字。两面相合，才可把未入选、可选、必选的判断推及全部最小解。
- 各法给出的可行例数依次为 29、135、133、158、159。这 614 例用以验证各字的可选性，不是最小解的总数，也不能据出现频率推断可能性。“可换”只表明另有一个最小解可以取舍此字，有时还须同时调整其他字。各例均不表示文献次序或年代。
- 搜索时先从共用一件的字群和互为必含供字的循环入手，在小组之间找尽量多的互不相交组，再选起字以覆盖各组。若有余字拼不出，余字本身便是一组。试去其中一字并取尽能推出的字，反复缩小余组，再把所得的组加入约束。附表保留证明所需的分组和实选结果，复核不依赖原搜索顺序。

### 复算第九轮

Python 3.10 以上，在仓库根目录运行。仅用公开表即可核算前轮基数、合并试案、起点和先后关系。ninth.py 同时核对前版的逐对计数，并对编号 15 用逐字删除法复验批量计算。默认不改表。

```sh
python scripts/eighth.py
python scripts/ninth.py
python scripts/gaps.py
python scripts/minimum.py
```

minimum.py 默认核对分组、交叠、选择、逐轮合计和例一供字的先后。要验证每个下限组和全部 614 套解的实际拼形，只需按 [inputs.tsv](../legacy/inputs.tsv) 提供 TangutIDS.txt、sup.json.gz，脚本核对两项 SHA-256。seed_blocks.tsv 是待验的证明材料，不能用 --write 覆盖。find_minimum.py 另从两份输入和加案表重新搜索下限及足数的列法，不读取 seed 系列各表。它核验五个最少数，不要求重现每套解的具体选字。

核对形音来源和语料时，按[既有输入清单](../legacy/inputs.tsv)和[第八轮说明](#复算第八轮)备料。异写沿用 few11var.html。dates9 复用 lineage 的碑录、正文和俄影定位，Parquet 读取需 DuckDB，也可沿用同名 JSON 转储。完整外部语料依各自条款取得。indica 默认按 attest.json.gz 的版本和行次计数，可另存[第 909689 版](https://wikisource.org/w/index.php?oldid=909689)原始页面，在 indica 命令后加 `--html 路径` 核对小字标签及梵语行。模板改版可能改变标签。逐字评语为考释意见，重跑核对其所依记录与计算条件。

```sh
python scripts/motives.py --inputs ../tangut-inputs
python scripts/redivide.py --inputs ../tangut-inputs
python scripts/minor9.py --inputs ../tangut-inputs
python scripts/indica.py --inputs ../tangut-inputs
python scripts/ninth.py
python scripts/dates9.py --inputs ../tangut-inputs
python scripts/gaps.py --inputs ../tangut-inputs
python scripts/minimum.py --inputs ../tangut-inputs
python scripts/find_minimum.py --inputs ../tangut-inputs --mode all
python scripts/viewer.py
```

只有重建派生表才在相应脚本后另加 `--write`，按上述次序运行。viewer.py 直接重建两份网页。第八轮的定位表保留当时的 65 组代表字，新增十组见第九轮位置表。

## 第八轮

[按字查](https://mangooding.github.io/tangut-atlas/tables.html#eighth) · [按层次查](https://mangooding.github.io/tangut-atlas/tables.html#order_full) · [原 32 解逐项对照](https://mangooding.github.io/tangut-atlas/tables.html#order_cross)

疑难 80 字是 207 字的子集，少证 28 字又在疑难组内。四表合收 41 条试案记录。同一字的同一对供字可因依据不同而重列，按目标和两个有序供字去重得 39 组，按目标去重得 36 字。分组的余数依次为 171、62、22。表中“形式”指各分界可选的不同供字组合数之和。一个字可以有许多拼法而没有足以选定的解释，也可以靠异写、省中、笔段或框嵌列案。

| 文件 | 行数 | 内容 |
| --- | ---: | --- |
| [eighth](eighth.tsv) | 207 | 逐字登记试案、未拟原因和局部证据。首条只供索引，替代解法见据表 |
| [order_full](order_full.tsv) | 409 | 原组每字层次。八解按 order_keys 最后八行排列，0 是先给的字 |
| [order_modes](order_modes.tsv) | 9 | 原表及加入新字后依次开关共尾、刀条、同音三种条件 |
| [order_keys](order_keys.tsv) | 248 | 各条件下穷举的最小起点组合。先给未拟字，三层人数不含起点 |
| [order_cross](order_cross.tsv) | 32 | 原有各解在八轮合表的排法及其对应的两个新最小组合 |
| [order_required](order_required.tsv) | 23 | 逐字扣留后不可得到的有案字。16 对八解恒先，7 对随起点而变。末列从左到右对应 order_modes 第 2 至第 9 行数据，1 为该条件所有最小组合下均须在先 |
| [lineage_loops](lineage_loops.tsv) | 10 | 旧五对的共段、层次、切字、四栏异同和不带对字的见例 |
| [lineage_routes](lineage_routes.tsv) | 5 | 既有字的备选来源，不另计新案 |
| [lineage_cases](lineage_cases.tsv) | 6 | 本轮四个新字的词族与义类试案。梵语一字有三种对读 |
| [lineage_sanskrit](lineage_sanskrit.tsv) | 18 | 汉释含梵的双字词与杂类字位，含反例 |
| [lineage_counts](lineage_counts.tsv) | 8 | 各种字首、字尾共段分布及全组可取的数目。5 表示至少五字 |
| [lineage_families](lineage_families.tsv) | 18 | 合式全组的词序与两表结构。全收三字以上组，二字组仅列涉及本轮者 |
| [lineage_segments](lineage_segments.tsv) | 345 | 二百零七字每一处连续分界的可供字数及不同材料内的有序供字对数 |
| [lineage_split](lineage_split.tsv) | 27 | 单件字与另一字分取两件的 927 组，按固定字与位置合计 |
| [lineage_swaps](lineage_swaps.tsv) | 4 | 待考字用件和重数全同的其他字及同词例 |
| [lineage_partial](lineage_partial.tsv) | 11 | 仅一端有据或另有单字解法，未计入双源案 |
| [lineage_dates](lineage_dates.tsv) | 7 | 用碑录和词书实际所见字起步，分别按单件齐备与整字递推计算 |
| [lineage_locations](lineage_locations.tsv) | 264 | 相关字的碑录段号、正文、俄影位置。夏词和汉语左注分别列出 |
| [resound_cases](resound_cases.tsv) | 19 | 四栏拟音、词伴、释文等互证的试案。附每一件的取位及异写来源 |
| [resound_scan](resound_scan.tsv) | 207 | 四栏可比、词伴、逆切、省中与外框的逐字检验 |
| [resound_trials](resound_trials.tsv) | 9 | 合音或异调嵌件的原候选，含未选取的对照 |
| [resound_control](resound_control.tsv) | 18 | 九种规则分全体与疑难两组的读音重排对照 |
| [resound_neighbors](resound_neighbors.tsv) | 34 | 两邻有共同词伴的三字串，含德行集第十段 |
| [lexeme_cases](lexeme_cases.tsv) | 12 | 同译异词、局部语境、词义及异拆对读，三字与 resound_cases 重见 |
| [lexeme_scan](lexeme_scan.tsv) | 207 | 各字的词例和前后文可检情况 |
| [lexeme_links](lexeme_links.tsv) | 141 | 形式上可供两段的词与前后文，含不采的解法 |
| [lexeme_order](lexeme_order.tsv) | 3 | 双字词按有无逆序及构件是否对调逐步限制 |
| [lexeme_turn](lexeme_turn.tsv) | 3 | 字序可倒且构件对调的三对实词 |
| [lexeme_notes](lexeme_notes.tsv) | 6 | 词例与字形有别解而未列作新双源案的理由 |
| [lexeme_tests](lexeme_tests.tsv) | 4 | 词义与字形互查的分母和检验 |
| [scarce_cases](scarce_cases.tsv) | 4 | 少证组中同码、异写与笔段四条试案 |
| [scarce_notes](scarce_notes.tsv) | 28 | 旁证最少组逐字考按。仅记这一轮笔码、异形检查，其他途径见 eighth |
| [scarce_strokes](scarce_strokes.tsv) | 124 | 有序词内分取笔段的记录，命中不等于采用 |
| [scarce_check](scarce_check.tsv) | 12 | 六种取法分别以 28 字和 5,920 字为分母的对照 |
| [scarce_back](scarce_back.tsv) | 35 | 后字异写回补前字的宽式八向检索 |
| [scarce_compare](scarce_compare.tsv) | 586 | 各取末五码及逆序同训等条件的全体比照 |

### 复算第八轮

在仓库根目录用 Python 3.10 或更新版本。只用公开表即可复核第七轮的 32 组起点、新案的合并、从每组起点能推出的字和先后关系。各表的取件和考按是待检验的输入。默认逐行比对，只有带 `--write` 的相应脚本会改写派生表。

```sh
python scripts/resound.py
python scripts/lexemes.py
python scripts/eighth.py
```

核对原始词表、引例及拟音，沿用[输入清单](../legacy/inputs.tsv)、第七轮的异形表和《掌中珠》合编条件。lineage 调用 pearl.py，使用 DuckDB 和四个 Parquet 文件，也可读取其同名 JSON 转储。碑录取 attest.json.gz 中的 wikisource-liangzhou-stele，按电子录文段号索引。补充材料只公开本研究的定位与分析，原作另按来源条款取得。

```sh
python scripts/resound.py --inputs ../tangut-inputs
python scripts/lexemes.py --inputs ../tangut-inputs
python scripts/scarce.py --inputs ../tangut-inputs --variants ../tangut-inputs/few11var.html
python scripts/lineage.py --inputs ../tangut-inputs
python scripts/eighth.py
python scripts/viewer.py
```

同一解法的两字都须已知，几种解法有一种具备即可。仅从 409 字以外起步可排 226 字。若先给未拟的 171 字，可排 231 字。余 7 字中任选最少 3 字先给，八种组合都可排完。给定每一组合，再逐一扣住任一有案字，直到其余字都不能续排。扣住甲使乙排不出，才将甲记作乙的必要前项，含间接关系。表 76 中的 16 对在八解中都符合这一条件。开关三项旁证，八种条件共 216 种最小组合，仍有 13 对全合。order_keys 另含七轮的 32 解。规则允许多解，求得的是在本套试案下不可免的先后。

## 第七轮

| 文件 | 行数 | 内容 |
| --- | ---: | --- |
| [seventh](seventh.tsv) | 239 | 逐字登记本轮的途径、例解和限度。音、词、珠、少四路，字数去重，记录数保留不同检法 |
| [strata](strata.tsv) | 409 | 每字列供字对、据表和三种起始条件下的层次。待证表示有案而不能排入，未拟表示无案 |
| [anchors](anchors.tsv) | 32 | 先给未拟 207 字，令有案 202 字均可排入的全部最小增补方案 |
| [suppliers](suppliers.tsv) | 533 | 对每一供字，分别列至少一案用到和各案都用到的目标字 |
| [few_notes](few_notes.tsv) | 32 | 少证字逐条考按。试案四字列供字与所取部分 |
| [few_forms](few_forms.tsv) | 32 | 含异写的段频、可拼对、倒置与两序都成词的供字。独见不等于原始 |
| [few_exchange](few_exchange.tsv) | 13 | 少证字与邻字的差段，在第三字异写中也见的各对 |
| [few_check](few_check.tsv) | 3 | 遮音对照。分母分形对和有方向的读音试验，缺音栏的零不作反证 |
| [tone_seed](tone_seed.tsv) | 6 | 三行二列，分字核对音栏、《同音》字位和切语计数 |
| [tone_grids](tone_grids.tsv) | 3 | 克栏的排法与分层期望 |
| [tone_outside](tone_outside.tsv) | 88 | 六字以外，同部位用同一首末件的检字记录。按部位计 |
| [tone_test](tone_test.tsv) | 7 | 借音括号的分层比较，尾率依组合数算，有事后选择 |
| [tone_trials](tone_trials.tsv) | 116 | 四栏音读及音义的初筛，保留后续未取者 |
| [tone_cases](tone_cases.tsv) | 95 | 声韵、音义诸案。17 字可有多解。各条同列原序和限制 |
| [tone_control](tone_control.tsv) | 9 | 四栏可核字的实得与层内对照。按件数与借音括号分层 |
| [tone_changes](tone_changes.tsv) | 7 | 字形对应与反例 |
| [tone_neighbors](tone_neighbors.tsv) | 3 | 两供字同读同切，与待考字至少同韵号或声母 |
| [word_abb](word_abb.tsv) | 22 | ABB 词形及取件核对 |
| [word_cases](word_cases.tsv) | 13 | 词证试案 11 字。与音读方案重出二字 |
| [word_changes](word_changes.tsv) | 115 | 两词同加同换，含异拆。主表 102 例 |
| [word_frames](word_frames.tsv) | 45 | 同译同位及相近词例 |
| [word_tests](word_tests.tsv) | 21 | 词种、可比对、可检字等各依该行条件 |
| [word_transfer](word_transfer.tsv) | 24 | 从整词改法回查单字，含植栽、蚯蚓用件的反例 |
| [palm_map](palm_map.tsv) | 844 | 旧版各格四栏的取值方式、画框和对照稿地址 |
| [palm_index](palm_index.tsv) | 844 | 改订后各格的标记和字串长度，含分隔与存疑符号 |
| [palm_edits](palm_edits.tsv) | 34 | 校记及本次改读，栏字段为短线时照留前录 |
| [palm_ends](palm_ends.tsv) | 9 | 题签、刊记、跋、手校记及首尾诸叶 |
| [palm_plates](palm_plates.tsv) | 81 | 原表页行列与推定格位，按出版物原栏逐一编号，异形查图 |
| [palm_hits](palm_hits.tsv) | 32 | 夏词及左注的逐字位置。贻安堂 13 处、俄影分栏 19 处，含重出 |
| [palm_pairs](palm_pairs.tsv) | 10 | 同本两格整串右注相同，夏词仅一字不同，正文 8 对、俄影 2 对 |
| [palm_elision](palm_elision.tsv) | 2 | 删内部一件后与本字一段相合，李栏同余音、同韵调而异声母 |

### 复算第七轮

以下在仓库根目录运行，Python 3.10 以上。第一组只需公开表，核对记录和取件次序。第二组另用前版约定的外部输入。各脚本默认比对，生成时才加 `--write`。few_notes、palm_map、palm_edits、palm_plates、palm_ends 和 basis 含编者的判断或定位，不由统计程序自动产生。新字形表取自[魏安异形表](https://www.babelstone.co.uk/Fonts/Tangut_Variants.html)，原页另存为 few11var.html，版本指纹见 few.py。F 号为字体的私用区标识。

```sh
python scripts/tones.py
python scripts/words.py
python scripts/seventh.py
python scripts/strata.py
python scripts/viewer.py
```

```sh
python scripts/tones.py --inputs ../tangut-inputs
python scripts/words.py --inputs ../tangut-inputs
python scripts/few.py --inputs ../tangut-inputs --variants ../tangut-inputs/few11var.html
python scripts/pearl.py ../tangut-inputs
python scripts/seventh.py --inputs ../tangut-inputs
python scripts/strata.py
```

依据第六轮未列途径的字取 239 字。试案不以形段可切为充分条件。前两条复算所用拟音字段来自 entries.json.gz，李、龚、三宅、克分别取 0、1、3、4 列。三宅栏末位按等别读，另核调类。括号分层取汉释含左括号“【”为标记。音义比较去括号及沿用停用表后，限至少共用一个覆盖至多 30 字的汉字，且须另有同段同义例、同词或共两字。重排固定供字池及各目标字分界，按件数及有无括号互换整套音读。合音属于取件试验。不得把模拟供字对回填反切原录。词比较以词序定位，GHC 整词读音与单字音栏有时不同。

strata 合并七轮实际采用的 202 个目标字，按目标、两供字和来源表去重，不按所有机械可拼式排层。同一个案两供字都已给定才可入下一层，异写与笔段方案照收。sound_pairs 删去旁组，flips 只取第六轮指定的四个词序，三条手校说见 sixth 的说明。一次只给 409 字外的字，一次还给 207 个未拟字，一次只隐去本轮的 239 字。每次都从头算。anchors 穷举第二种条件下剩余 12 字的子集，到最小可行基数为止。计数依赖已登记的解释，不能用作字的创制年代。

### 《掌中珠》对读本

本地重建请按[使用说明](../NOTICE.md)取得 [FlagRain 固定版本](https://huggingface.co/datasets/FlagRain/TangutOCR-Bench/tree/fe7c0abadff5d96b3b6c6935a45b623a6e894510)四个子集，以子集名加 `.parquet` 置入输入目录。需有 duckdb 的 Python 模块。也可提供相同顺序的 JSON 数组，每行依次为 id、page、folio、role、text。四个原文件 SHA-256 如下。

```
0c4da6534c6ca776690a1aa99f0901e6f3c4c281021e32aa3f008e306535f124  luo_glossary.parquet
6f184e318d21864c092f54ca8c6cc0d63a26437e8202705b9fb152dd6c71acba  luo_preface.parquet
6216d505fe313d8c6f63bdb3242433a8f87839912d1c93eb067c92cb3a66aa5e  zzz_typeset.parquet
2525dd5f6d054cd7661b57d78daa24be8e6cb400f10cab8bd1b318230f676962  zzz_wb.parquet
```

校核表不需要书影。生成影录合编时，另按[贻安堂本](https://doi.org/10.20730/100354804)原图次第备齐 46 幅等比宽 2150 像素的 JPEG，存入输入目录 `zzz/00000.jpg` 至 `zzz/00045.jpg`。高清局部可选，文件名如 `details/30.3.2.jpg`。运行 `python scripts/pearl.py ../tangut-inputs --dest ../private-edition`。结果仅供个人研究。TSV 共 3,237 行，底本 934 行含 844 格、9 条卷端记录、81 栏附表，另列俄影 1,218 组和排印选页 1,085 行。三个计量单位不同，不能合称词数。

坐标为从一开始的图、栏、格。画框依左上角横纵位置、宽、高。旧标及新表四栏顺序为右注汉字、夏词、汉译、左注夏字。palm_map 中 @p、@r 分指贻安堂与俄影分栏号，冒号后为从零起、右端不含的码点区间，斜线为同格并列。正文的“初、录、俄、拟、试、校、订、空、题”区分旧录、采用分栏、参俄影、拟补、试读、前校、今订、未录、篇题。空白不一概判作原缺。palm 表和 palm_refs 仍记前版状态。卷末正误、补遗以分栏书影保存异形，摘记未尽隶定。文中“图”若无另注，指该藏本的图号。

## 第六轮

| 文件 | 行数 | 内容 |
| --- | ---: | --- |
| [sixth](sixth.tsv) | 283 | 逐字列供形方案数、前后取音、倒取词数、考订与方案。分组“少”包含于疑难组 |
| [least](least.tsv) | 38 | 少证组逐字附构件频数、等长一换、正逆词序与考按 |
| [rare_followup](rare_followup.tsv) | 38 | 手录考按与原提案页号。旧拟位和现码分列，有冲突时按此表校读 |
| [links](links.tsv) | 46 | 29 字。按连续构件核对词书、释文、反切及双栏读音 |
| [lexical_trials](lexical_trials.tsv) | 119 | 正序全部分界，57 字。包括未取的拼法 |
| [flips](flips.tsv) | 134 | 倒取一条双字词的两字，58 字。校首件只影响 U+185B2 |
| [traces](traces.tsv) | 19 | 10 字的连续笔序取法，含传本切字、他条切字和释文 |
| [trace_control](trace_control.tsv) | 7 | 按字头重排的均数、实数及容许一笔之差的复查 |
| [adjacent](adjacent.tsv) | 4 | 有数码位、同韵内相邻、同读同切的两字各取首尾 |
| [paired_words](paired_words.tsv) | 8 | 词中两字同加一段，仍依次成词，核三栏读音 |
| [roots](roots.tsv) | 36 | 六族 35 字。去首两件，考察余段本形或末加 <img src="../assets/type/1888C.png" width="29" height="28" align="absmiddle" alt="U+1888C">的对应。一个字有两例 |
| [sweep](sweep.tsv) | 3 | 各栏同韵调余音而声母不同的字对数，共段左右所余和两声母组成的各式有几种配对 |
| [crossings](crossings.tsv) | 21 | 李、龚、三宅三栏分别得 7、5、9 组。甲乙按声母排序，左右增仅指构件序的前后 |
| [conditional](conditional.tsv) | 9 | 保持同列余音、韵号、调的声母重排期望。六字另按借音括号分层。空栏未计算 |
| [trios](trios.tsv) | 56 | 三行二列全部排法，含未合的 18、18、17 例。QY 数供对照，与借音括号口径不同 |

`sixth` 按第五轮未列途径的字头取集。构件序沿用前一版的四处校订。倒词表另设校形层。供字限 5,324 字，目标在池外。按形数以每个分界和有序来源对为一式，供字须相异，片段在同一字重复出现只算一次。单边取音数独立按分界累加，另一边可以无供字。合读限定同一分界。顺取声要求声母同而余音异，顺取韵要求声母异而余音、综合韵、调均同。空值表示不能比音，零为已检无解。单边相合不保证两段能拼全。

本切按位置与上下字三项去重，包含承切。构件法用 5,989 字，笔序法按可核笔画码取字。两法的 164、166 各有分母。正序词表和倒序词表则从两字皆可分件且相异的 15,831 种词（原总数 16,048 含重叠词 217 种）中取，排除目标字自身。倒序允许同一词多种分界。少证组的段见字数含本字，换件邻字不含本字。

声韵重排由 `patterns.py` 逐项计算。令同列为同余音、同韵号、同调的字。每列在本组内无放回分配声母，各列独立，按所有相异的行声母组合求和。再分层用词表释义是否含“【”。三宅栏保留等别数字，声调另核。四字用同向字对组合，六字用三行或三列的相同分界关系。交换行列次序、同一关系的不同切分不重计。候选可以共享字，均数并非检验概率。各表的字面来源和证据限制详论文第四十二至五十二节及附录五。

## 原有各表

| 文件 | 行数 | 内容 |
| --- | ---: | --- |
| [inventory](inventory.tsv) | 6,177 | 码位、可否纳入、末端件数、历次复核类别、中文字段可用性 |
| [addition](addition.tsv) | 2,327 | 全形增件的前项、后项、所增构件、位置与音类关系。前后仅按件数排列 |
| [substitution](substitution.tsv) | 694 | 同一布局、同一新版《同音》组号，仅一件不同的无向字对 |
| [near](near.tsv) | 1,201 | 原孤立字相关的近形字对及音义条件，和前两表分开计 |
| [review](review.tsv) | 409 | 待考字的主类及可重叠的证据计数 |
| [heads](heads.tsv) | 150 | 主检字头及选取的第一条释文位置。<img src="../assets/type/17F23.png" width="29" height="28" align="absmiddle" alt="U+17F23"> 另有一段，也无解 |
| [control](control.tsv) | 90 | 拆字字位、释义字位、原录二字、出现数及按原对能否切分 |
| [cuts](cuts.tsv) | 72 | 考察组 34 条及对照组 38 条分配。未找到的字头由相应样本表反查 |
| [hits](hits.tsv) | 33 | 同卷逐对检验的所有非零格。其余同卷格均为零。非对角格为错配 |
| [proposals](proposals.tsv) | 37 | 24 字的全部候选。每一行是一种取件分配，未给可信度排序 |
| [fanqie](fanqie.tsv) | 348 | 不同记录逐行保留，343 行可作部件检验 |
| [phonetic](phonetic.tsv) | 615 | 上述行涉及的字形序列、主检号及选列韵调。对照补例见脚本 |
| [related](related.tsv) | 81 | 换件、包含或局部相同，附音义比较类型 |
| [witness](witness.tsv) | 854 | 字与例句的对应，单元编号可用于去重，同一单元可含多个字 |
| [palm](palm.tsv) | 844 | 图、栏、格的定位，四栏录入状态、疑字数、异本位置、分栏记录号 |
| [palm_refs](palm_refs.tsv) | 24 | 本次考察字与底本栏位的对应，w 表词字或序文，s 表给汉字注音 |

## 四订部分

| 文件 | 行数 | 内容 |
| --- | ---: | --- |
| [fifth](fifth.tsv) | 294 | 第四轮尚无两字式的全部字头，列分层、构件序、拟音、取件途径、参照词对数、数字《文海》收字与明切 |
| [forty](forty.tsv) | 40 | 旁证最少的四十字，列音类、换件和同位词对。可按字查前轮 `rare_notes` |
| [strokes](strokes.tsv) | 40 | 据 Unicode 来源号对读 N4522 的旧拟位、页数、笔码及另核的同码例。旧拟位不加 U+，不可作为现行码位 |
| [spellings](spellings.tsv) | 9 | 八个有索氏转录的字和另一个有同号别字的字。对音排除本字，去转录末尾的 1、2，保留附标 |
| [bridges](bridges.tsv) | 40 | 九字的分配记录，列供字、取形、两种读法的冲突或字书及词序定位。每字可有几组供字 |
| [supplement](supplement.tsv) | 3 | <img src="../assets/type/17DCA.png" width="29" height="28" align="absmiddle" alt="U+17DCA"> 两种前字与 <img src="../assets/type/179A9.png" width="29" height="28" align="absmiddle" alt="U+179A9"> 一种试解，依赖异形或现代汉译。参照栏分别记正字或共有汉字 |
| [contexts](contexts.tsv) | 35 | 另两字在同一处换一件，且在词内与同一个字相配。每行存两条词序，同译只按汉译文本逐字相同比较 |
| [corner](corner.tsv) | 120 | 已有第四字形的路径。甲乙同行、乙丙同列，以丙的声母和甲的余音、综合韵、调拟读第四字 |
| [corner_counts](corner_counts.tsv) | 2 | 先列所有三字路径，再分缺形、无可比音、可核。末两栏分别按命中字头和路径计 |
| [offset](offset.tsv) | 5 | 对前加和后加两种形式枚举异声配对，再按两列、三列检查。校形、还原“筑”、去 QY、同收字两栏分开计 |
| [offset_examples](offset_examples.tsv) | 7 | 严合的各列及指定两段的异声反例。后字声母也须相同才能组成第二行 |
| [parallel](parallel.tsv) | 31 | 对六族合读后字逐次标出所取段的位置，□ 是所取部分。“同取法同声类另例”列同族、后字同声母、去掉部分及位置均相同的别字 |
| [labials](labials.tsv) | 12 | 收 <img src="../assets/type/18918.png" width="29" height="28" align="absmiddle" alt="U+18918">、<img src="../assets/type/1899B.png" width="29" height="28" align="absmiddle" alt="U+1899B"> 且第一切两字可比，或第一切下字作 <img src="../assets/type/18042.png" width="29" height="28" align="absmiddle" alt="U+18042">、<img src="../assets/type/182EE.png" width="29" height="28" align="absmiddle" alt="U+182EE"> 的全部字头，唇音外另列七个对照 |
| [repairs](repairs.tsv) | 3 | 表外两字的切语与构件，24.212 的两个条目保留各自字位。原式保留算符不足处，不据此更改样本 |

### 计数与区别

`fifth` 的“少”40 字、“难”73 字合为 113 字，另 181 字标“余”。主表与另案分别按字头去重。不能把取件分配数、借用正字的异形数和同位词对数加到字数中。主表不因某组缺语料而任意放宽。词例号沿用原表 1 起算的顺序。

`bridges.py` 比较各栏转写时，要求同一套转写里的三个字一致地切分。Miyake 末数不代表韵表调类，另取韵表调号。脚本打印两种试验，一种已给读音并作层内换配，一种遮去读音后按声母一致和余音票数提名。表 36 只列后一种。无答案和答错分开。三法由本批例子引出，均无独立测试集。

`grids.py` 在原版四处校形之上复验。表 32 只还原其中“筑”一字时，其他三处保留。每一共段均非空，两种形式各另有剩余。选择两列或三列时必须用不同字头，严合另要求列间余音、韵、调组成的三元组相异。表 33 正向取首段表声母，逆向取末段。检验顺序先给三字再揭晓第四字。缺形的路径只计总数，不把新拼出的序列当成实字。

`repairs` 用数字本 `heads` 的 `stated`、`via` 区分明切与承用。只试反切字段去 a–d 标签后的头两个字，各取一段连续构件，复合注音符号未作多读校订。另用原始字形表检查原先未纳入的字，保留标记。<img src="../assets/type/174DC.png" width="29" height="28" align="absmiddle" alt="U+174DC">、<img src="../assets/type/1731C.png" width="29" height="28" align="absmiddle" alt="U+1731C"> 两字补上下算符的依据见论文第三十六节，检索只依未补的末端序列。

`strokes` 是编校表。<img src="../assets/type/17AD8.png" width="29" height="28" align="absmiddle" alt="U+17AD8"> 和 <img src="../assets/type/17AD7.png" width="29" height="28" align="absmiddle" alt="U+17AD7"> 的笔码第五位据 N4522 页 341、342 分别为 A、D。电子本异文见论文第三十八节。笔码相同没有指明部件间的相对位置。“核见同码拟位”只列另行核实的同码条目，空白不保证无异写。

## 三订部分

| 文件 | 行数 | 内容 |
| --- | ---: | --- |
| [fourth](fourth.tsv) | 304 | 每字一行，列来源号、可用本切数、拟音可比性、取件、换件及作切字次数 |
| [fourth_pairs](fourth_pairs.tsv) | 32 | 十字的取件分配。逐条列前后供字、所取段、原序、读音和定位 |
| [fourth_reverse](fourth_reverse.tsv) | 377 | 待考字给别字注音的用例。字位须和被切字合看 |
| [frames](frames.tsv) | 42 | 双字词中同一位置换一件，列不变的词伴、两词的序号和构件序 |
| [rare_index](rare_index.tsv) | 45 | 旁证最少组的来源号、字书位置、转录单元和仅差一件的参看字 |
| [rare_notes](rare_notes.tsv) | 45 | 按字撰写的考按，与上表按字头相连 |
| [square_counts](square_counts.tsv) | 3 | 李栏全体、两栏同收字依李栏和龚栏分别重数的四格结果 |
| [squares](squares.tsv) | 12 | 声母与韵调成行列的四格，另标是否连同余音也相合。同组可跨栏重见 |
| [square_control](square_control.tsv) | 4 | 两行、三行各检验一次固定或不固定首件时的换配期望 |
| [tails](tails.tsv) | 34 | 六族逐字的余音选项、合读参照和隐去本字后的结果 |
| [family_test](family_test.tsv) | 6 | 分族汇总。字数含无末段者，余音检验排除无末段者 |
| [tail_permutation](tail_permutation.tsv) | 26 | 在各族内重配末段和读音，列每种命中数下的分配总数 |
| [middle_test](middle_test.tsv) | 5 | 省去后字中间一件的参照例，含一条前人拟读 |

`fourth` 的“少”45 字与“难”75 字合成重点组。再计入“旧”10 字，得到原缺可比本切与释文的 130 字。其余 174 字标“余”。按字头去重后，十字有取件假说，另二十一字有同位换件。若要求余音逐符相合，须从十字中另扣仅合韵调的 <img src="../assets/type/1817C.png" width="29" height="28" align="absmiddle" alt="U+1817C">。同条省中两例凭字形及共现，未要求合音。

四格比较取构件序的每一种连续二分。纵列严格相合须兼合余音、综合韵和声调。分层换配保留声母、调、QY 归属，另试保留首件。期望值是各布局相合概率之和。三个两行四格可以出自同一个三行六字组，不能据此计算三次独立成功的概率。

六族留一检验先将各族成员全部从参照库中剔除。再隐去待测字，用同族其余各字的合读后字选声母。每字对每种声母至多一票，最高票须独占且不少于二票。所选声母能否缩小余音选项，须连同选项数和是否命中一起读。

## 再订部分

表中“难”指前次未得两字拼法，且缺可比较的反切与本条释文的 142 字。“余”为同样未能拼合的另 194 字。未见均限于所用表格和版本。除手编的考按和基础例组，以下数据由 `scripts/revisit.py` 产生。末端构件按次序比较，布局另核。空白与零有别，前者可以是无读、未收或不适用。

| 表 | 行数 | 如何查读 |
| --- | ---: | --- |
| [third](third.tsv) | 336 | 每字一行，三项材料覆盖、两字拼法及与别字的关系。分配记录数含不同位置和途径 |
| [joins](joins.tsv) | 66 | 32 字的两字取件。所列两段按顺序合为全形。字书记录含异条旁见，词序从 1 起算 |
| [judgments](judgments.tsv) | 32 | 每字一则手编考按，供字的歧义、读音差异与异义分开处理 |
| [changes](changes.tsv) | 48 | 同词而换一件、移位、长短相含，或同拟音同韵调而换一件、添末件。12 字与取件表重合 |
| [collation](collation.tsv) | 441 | 待考字与字书单元的组合。原排除表不取“声”。层内项含自身。层内命中除以层内项，求和得表 16 换排均数 |
| [pending](pending.tsv) | 45 | 附录三的字头和韵表行号。三类旁证全空且未得两字式和换件等关系的疑难字 |
| [series](series.tsv) | 6 | 同首两件、至少四字能分声母、声母相同、余音不止一种的全部字群。未读字不计入分母 |
| [position](position.tsv) | 9 | 表 17 的各项分子、分母。单件比较须在同一序位，另列扣除 QY 的数量 |
| [onsets](onsets.tsv) | 22 | 两个声母族。以余音、综合韵号和调类为一组，分别列不限后字声母类别、依族限制、曾在别条用作下字、又曾给同声母者作下字的结果。各步均排除本字及与所拟声母相同的后字 |
| [lost](lost.tsv) | 23 | 三个失读字所有合条件的后字。另列充作下字的一个字位，同声母者优先。空格不补拟 |
| [recut](recut.tsv) | 9 | 两族的传本反切及回切、kh- 例的甲乙切。逐次对形，记录保留重复出处 |
| [attested](attested.tsv) | 22 | 4,755 组互异的反切三元组中，前段从上字首件开始、后段见于下字者。先合并同一切法的出处，再按分界计数 |
| [trial](trial.tsv) | 1 | 解除待考字供件限制，两个供字须各有不依赖被试字的本条反切。列出供字各自的字位 |
| [rime_relax](rime_relax.tsv) | 7 | 仅改下字的余音限制，综合韵调仍同。上、下字另见次数按所切字与位置去重 |
| [rime_sets](rime_sets.tsv) | 6 | 至少同末两件而各有首段，声母不同且余音和韵调一致，至少一字在本批。保留同末段全部可比字，含不合者 |
| [smallsets](smallsets.tsv) | 175 | 涉及本批的连续段，见于二至五字，单构件另收孤例。一个字可见于多组 |

同条取件的范围是《同音》《文海宝韵》两个书类的转录单元，检索本字出现的各处，去本字和九个常用释词，允许两个字各取任一连续段。联词从两个相连的双字词找供字，例如甲乙、乙丙，试取乙丙以成甲，词序可反。词与字书并用要求两个供字各属一路。音与邻字取至少两表相合的同音参照和一个在转录中紧邻本字的字。原始转录合计 7,819 个单元，邻字检索不限上述两书。各路使用了相同的字形与部分相同的语料，不能当作独立的复证。

复算时沿用前次 385 字、分组、拟音处理和四处校形。表 16 的换排按书类、难或余、目标构件数分层，保留已去除原目标的供字集合，再去掉新目标。表 19 在全体音韵可比字中检索，范围大于侧重不同来源的 5,324 字。余音条件依原字段逐符比较。计数不能替代版本校勘。

## 增订部分

| 文件 | 行数 | 读法 |
| --- | ---: | --- |
| [recheck](recheck.tsv) | 385 | 每字一行。甲为缺原条的 29 个 QY 字，乙为另 153 字，丙为按原条未合的 203 字。韵表行用 seq 号，多条并列 |
| [sound_pairs](sound_pairs.tsv) | 205 | 一行一种来源配对和分界。甲 36、乙 84、丙 22，另 63 行为旁证组，不计入 385 字 |
| [variants](variants.tsv) | 4 | N5206 中与 QY 有关的构件序校改。校前校后各记录拼法总数和逐对来源，同对不同分界可重复 |
| [exchange](exchange.tsv) | 2,260 | 同组、同声母、同调条件下的逐格结果。供音字只供余音、韵号和调，不供字形。对角即原配 |
| [word_pairs](word_pairs.tsv) | 8 | 六字的八种同词取件。原文件 words 数组从 1 起数，重复词序不增加拼法数。两段见字数均按字头去重 |
| [lex_test](lex_test.tsv) | 109 | 可交换的同词字表，分有无原条及不同同词字个数两层。各行的层内命中数除以层内字数，再跨行相加即期望 |
| [unplaced](unplaced.tsv) | 26 | 文字栏未收的 26 字。换一件限等长同序，含同批待考字。前段、后段全字分别列出各分界的可能，双拼须在同一处分界 |
| [prefix_test](prefix_test.tsv) | 37 | 从有可分读音的字逐个抽去自身，再依首段预测声母。只列满足门槛的字。亲缘字族重叠，不作独立样本 |
| [whole_test](whole_test.tsv) | 231 | 按构件序能分作两个整字的有读字及其来源组合，不要求原有层级不变。逐对比较声母及余音，未预设两音一定相合 |
| [basis](basis.tsv) | 75 | 手编例组，八订稿增至 75 项，列代表字、功能、参看字、出处和限制。与原表 5 个全形起点的选取口径不同，不可相加 |

### 复核规则

“缺原条”指在当前材料中，既无可比切字，又无进入原检验的释文。未据此断言历史上从未有过这些材料。<img src="../assets/type/17AD5.png" width="29" height="28" align="absmiddle" alt="U+17AD5"> 的韵表记录用 <img src="../assets/type/17B90.png" width="29" height="28" align="absmiddle" alt="U+17B90">，另一转录用 <img src="../assets/type/17B91.png" width="29" height="28" align="absmiddle" alt="U+17B91">，二字拆分同形，第一轮标记为不可比。韵表第 21 栏的 QY 只是一种来源标记，栏号从 0 计。旁证为考察范围外的另 21 个 QY 字。

- 音形检索用输入表 `li_fanwen` 栏，经 Unicode NFD 分出声母与余音，再复合为 NFC。起首 w 归声母，辅音后 j、w 随余音。1、2 分指平、上。其他调类、音值缺损、韵调不定或与调号不合者不进入音形检索。本文按转写符号比较，不能据以排除其他拟音体系。
- 从 5,989 字中排除 385 字与全部 QY 字，再按音韵条件取 5,324 字供件。取前字首段与后字连续一段，严格条件不许前字全音相同、后字同声母。总数按字、前字、后字、分界去重。同段若在供字中数见，取法标签依全、首、末、中顺序只列一处。分段用构件次序，不保证完整子树。校字只影响四个检索目标，不改供字库。
- 新、旧《同音》以声母类和数字小类为键，《文海宝韵》以卷、综合韵、调、小韵序为键。仅处理单行记录。供字库中拟音、韵调均同且恰有两项或三项分组相合的字，分别写入两栏。同一待考字两栏都可有值。单列这些参照，不能据以补原切。
- 首段法在全体有可分拟音的字中寻找同首段例，允许同一批字相互比较。首段不少于两件且须留下末段，取至少三例、声母相同、余音不止一种且至少一例非 QY 的最长首段。末段供字数只计上述 5,324 字。无首段假说时两项计数留空。
- 同词取件允许两个同伴分见于不同词，也允许另一待考字供件。交换时用同层另一字的整份同伴表，去掉目标本身。只检验同词关系与合形，不以同词为同义。词目来源、韵书所据版本及四条校记出处见 [NOTICE](../NOTICE.md)。

## 标号与计数

- `inventory` 三批代码互相独立。孤字批 −1 为不属此批，0 至 4 顺次为字书直接涉及、优先比对、宽松线索、仅有用例、尚待补证。733 批 0 至 5 顺次为取件有据、补出书证、待核材料、重点对照、较弱对照、暂无线索。510 批 0 至 7 为取件分析、书证或拟构、疑字与冲突、逐图试读、重点对照、较弱对照、未连线、反切合形。空栏为不属该批。
- `addition` 首次规则 1、2、3 分别为甲、乙、丙。规则累积，取不大于某值的行。起点求法见论文表 2。共反切比较转录的 via 字位，须与同组标记合用。
- `near` 操作 0 至 5 为内删一件、删块、换件、换块、局部相同、左右倒置。依据位码 1、2、4、8、16、32、64 各指新版同音、旧版同音、文海共切、合编同切、三家拟音同、中文索引近义、英文简义同，可相加。级别 1 为优先，2 为宽松。
- `cuts` 同段指二字至少有一次同处于按 <img src="../assets/type/180DE.png" width="29" height="28" align="absmiddle" alt="U+180DE"> 切开的片段，相邻可前后倒序。子树标记仅检查两段是否各与一个完整节点的末端序列相同。表 5 每次将限制加在全条搜索的基础上。
- `review` 关联、栏与例是条数，不是互斥的类别。按首要证据分类时用“主类”。在合编本标空而据字典号另有释义的三字另记，不改写原来源状态。
- `palm` 的零格为序文。录、初、校、俄、试、拟、空、题依次表示前人录文、本谱初录、据图修订、俄藏补读、沿用旧读、暂拟、空或不适用、编者题记。对照位置用“数据页.叶号.序号”。分栏编号可能跨格，必须去重。位数、单字数、词数不可互换。

## 核验层次

`analyze.py` 从关系表重算统计及条件置换分布。其车多项式算法把不共行列的分量分开，再按容斥求恰命中若干格的排列数。第一轮解释条件期望。增订脚本按小层的排列数直接计算尾部比例，仅用于描述材料。`from_sources.py` 从外部原料重算取件与交叉格。`fan.py` 单独枚举反切分配。`extract.py` 留给有原始合订网页的研究者，从本地原稿重新抽出研究表，另写新目录，音系小表单独校验。
