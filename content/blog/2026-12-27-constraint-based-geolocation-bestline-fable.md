---
title: "研究生知識寓言：沙海十二烽台與那條最緊的繩"
date: 2026-12-27T08:00:00+08:00
slug: "constraint-based-geolocation-bestline-fable"
draft: false
math: true
tags: ["寓言", "電腦網路", "網路量測", "IP 定位", "最佳化", "研究生知識"]
categories: ["技術寓言"]
---

> 本文的靈感來自今天的十大技術新聞（2026-12-27 早上用 Firecrawl 擷取，完整清單附在文末）。故事裡藏著一個研究生程度的概念，請先別往下捲，跟著故事讀到最後再揭曉。

---

### 第一幕：沙暴裡的鹽隊

沙海王國的國土是一整片看不到邊的沙丘。王國沿著沙海邊緣蓋了十二座烽台，每一座的位置都刻在王宮的銅版地圖上，一步都不差。

那年春天，一支載著鹽的駱駝隊在沙暴裡失蹤了。沙暴遮天，三步之外看不見人，火把和旗號都沒有用。

好在鹽隊裡有個老鼓手。王國的規矩是：烽台吹角，商隊聽到就擊鼓回應。每座烽台的守台人手上都有一只沙漏，角聲一出就翻沙漏，聽到鼓聲就按住，記下過了多少刻。

沙海還有一條祖傳的**風神律**：

> 聲音再快，一刻也跑不過十里。

角聲要跑過去，鼓聲還要跑回來。所以一個來回，一刻的沙漏最多代表五里遠。

十二座烽台輪流吹角，十二只沙漏都記下了數字。現在的問題是：鹽隊在哪裡？

### 第二幕：宰相的圓

宰相最會算數。他把每座烽台的刻數乘上五里，當作「鹽隊離這座台的距離」，然後在地圖上以每座台為圓心，各畫一個**圓圈**。

「十二個圓圈交會的地方，就是鹽隊。」他說。

可是十二個圈根本交不到同一點。宰相不慌，他找出「離每個圈都最近」的那一點，在地圖上重重一戳，派出搜救隊。

搜救隊照著那一點走，差點全員陷進死亡流沙，那裡連一根駱駝毛都沒有。

回來的隊長很不服氣：「沙漏沒有壞，風神律也沒有錯，為什麼會偏這麼遠？」

### 第三幕：老守台婆的「不可能」

最西邊那座烽台的守台婆阿漠，守了四十年的台。她聽完只說了一句：

「沙漏從來不告訴你他**有多遠**，它只告訴你他**不可能比這更遠**。」

她解釋給大家聽。聲音不會走直線，它得沿著峽谷繞、貼著沙丘拐。老鼓手聽到角聲，要先醒過來、摸到鼓槌，才能開始敲。鼓聲回來時，守台人自己也要愣一下才按住沙漏。這些都只會讓刻數**變多**，不會讓刻數變少。風神律說的是最快的情況，現實只會更慢。

所以宰相的錯，在於把「最多五里一刻」當成「剛好五里一刻」。每座台算出來的距離都偏大，而且偏大的程度各不相同，硬要它們交在一點，當然會交到荒唐的地方。

阿漠的做法不一樣：

1. 每座台吹三次角，**只留最快的那一次**。慢的那幾次多半是鼓手打瞌睡或風向不好。
2. 以每座台為圓心畫**實心的圓盤**，不是圓圈。意思是：「鹽隊一定在這個盤子裡面某處。」
3. 十二個盤子**疊在一起**，鹽隊一定在所有盤子重疊的那一塊。

這一塊保證沒錯，可是太大了。重疊區大到能塞下三片綠洲，王國所有的騎兵加起來也搜不完。

### 第四幕：烽台互吹

阿漠的小學徒阿麥問：「我們知道每座烽台在哪裡，烽台彼此吹角不就好了嗎？」

阿漠眼睛一亮。

那天晚上，十二座烽台互相吹角，每座台的鼓手都是熟手。每座台都在自己的沙盤上插木樁：橫的方向是銅版地圖上**真正的距離**，直的方向是**沙漏的刻數**。十一座別的台，就有十一根木樁。

接著阿漠拿出一條繩子，教每座台的守台人這樣拉：

- 繩子必須從**所有木樁的下面**穿過，不能壓到任何一根。
- 繩子的斜度**不能比風神律更平**。沒有聲音能跑得比風神快。
- 在這兩個條件下，把繩子拉到**離所有木樁越近越好**。

拉好之後，每座台的繩子都不一樣。

東邊那座台背後是迷宮一樣的峽谷，它的繩子很陡：每多一里，就多耗不少刻。北邊那座台面對平坦的沙丘，繩子斜得幾乎跟風神律一樣。還有一座台的繩子起點離地很高，原來是那座台的守台人反應特別慢，不管多近都要先多耗兩刻。

「從今以後，」阿漠說，「每座台看自己的繩子，不再看風神律。」

鹽隊的刻數放到各台自己的繩子上，換算出來的半徑都小了一大截。十二個盤子再疊一次，重疊的地方縮成一小塊，大約只有原本的七分之一。

### 第五幕：繩子拉得太緊的時候

第二天的沙暴更大。阿麥興沖沖地把十二個新盤子疊上去，卻發現**沒有任何地方是十二個盤子都蓋到的**。

東邊那座台的盤子，跟其他台的重疊區錯開了一點點。

阿漠看了一眼就懂了。東邊那座台的繩子是拿另外十一座烽台量出來的，而那些烽台剛好都在峽谷的方向。這一次鹽隊恰好躲在一條筆直的風廊裡，聲音比繩子預料的跑得快，算出來的盤子就太小了。

「繩子是從別人身上量來的，不是神律，」阿漠說，「風神律才是神律。」

她讓阿麥把最緊的那幾條繩子**一點一點放鬆**，往風神律的斜度靠，直到盤子重新疊出一塊共同區域。這塊區域比昨天大一些，但還是比只用風神律時小得多。

阿漠在那一小塊的**正中央**插了一面旗，又量了量這一塊有多大。「大概一天的腳程。派三隊騎兵就夠，不必全國出動。」

第三天清晨，騎兵在一口快乾掉的井邊找到了鹽隊。老鼓手的手還握著鼓槌。

### 第六幕：揭曉

國王問阿漠，這套方法叫什麼。阿漠說她不識字，是阿麥後來把它刻在烽台的石牆上：

> 刻數不說遠，只說不能更遠。
> 用認識的人量出自己的慢，
> 把每個「不可能」疊起來，剩下的就是答案；
> 疊不起來，就放鬆最相信自己的那條繩。

一千年後，網路工程師拿著同樣的問題來敲這面牆：**只靠來回延遲（RTT），能不能找出一台電腦在地球上的哪裡？**

這個故事講的是 **約束式地理定位（Constraint-Based Geolocation，CBG）**，以及它的核心技巧 **bestline 校準**。每個已知位置的地標（landmark）量到目標的最小 RTT，把它換算成**距離上界**，畫成一個圓盤；所有圓盤的交集就是目標可能所在的區域，交集的重心當作點估計，交集面積當作信心。bestline 則是讓每個地標用其他地標校準出「自己的延遲—距離關係」，把上界收緊。

---

### 真相揭曉：概念解析

#### 1. 今天的新聞：Roughly Here

今天 Hacker News 首頁上有一個小網站 **Roughly Here**（〈Finds where you are from network delay alone〉，188 分、85 則留言）。按下按鈕後，你的瀏覽器花大約十秒，向 AWS、Azure、Oracle、Hetzner、阿里雲等十幾家雲端業者在世界各地的公開端點發送小請求，量出每個端點的回應時間。它的說明寫得很直白：

> *"A reply cannot travel faster than light in a cable, so each time puts a limit on how far away you can be, and the limits together leave a small area."*

它不查 IP 資料庫、不要 GPS 權限，畫面上**白色的硬圈**是「光速極限」，**暖色的光暈**是最可能的區域，另外還會顯示一個「Local delay」數字。這三樣東西，剛好就是本篇要講的三個零件：距離上界（風神律）、機率模型（重疊區的正中央），以及截距（鼓手醒來的時間）。

#### 2. 問題背景：IP 定位的兩條路

找出一個 IP 的地理位置，業界主要有兩種做法：

- **資料庫法**：查 WHOIS、BGP、ISP 登記資料，整理成 GeoIP 資料庫。便宜快速，但遇到跨國企業網路、行動網路、Anycast 就常常錯好幾百公里。
- **量測法**：從一群位置已知的地標去量延遲。早期的 **GeoPing**（Padmanabhan & Subramanian, 2001）直接把「延遲向量最像的那個地標」當答案，所以結果只能落在地標本身的位置上。

**CBG**（Gueye、Ziviani、Crovella、Fdida，IMC 2004；IEEE/ACM ToN 2006）改了一個觀點：別把延遲當成**距離的估計**，把它當成**距離的約束**。這就是阿漠那句「不可能比這更遠」。

#### 3. 從延遲到距離上界

光在光纖裡大約跑真空光速的 $2/3$，約 $v \approx 200$ km/ms。RTT 是來回時間，所以

$$
\mathrm{RTT} \ge \frac{2d}{v} \quad\Longrightarrow\quad d \le \frac{v}{2}\mathrm{RTT} \approx 100\ \text{km} \times \mathrm{RTT(ms)}
$$

實際的 RTT 可以拆成：

$$
\mathrm{RTT} = \underbrace{\frac{2d}{v}\cdot\gamma}\_{\text{路由繞行}} + \underbrace{\tau\_{\text{proc}}}\_{\text{處理/接取}} + \underbrace{\tau\_{\text{queue}}}\_{\text{排隊}}, \qquad \gamma \ge 1
$$

繞路因子 $\gamma$（故事裡的峽谷）、處理與最後一哩延遲（鼓手醒來）、排隊延遲（打瞌睡）**全部都是非負的**。誤差只會往一個方向跑，這是整個方法能成立的關鍵：

- 把 RTT 當等式解（宰相的圓圈，也就是一般的 multilateration 最小平方法），等於把一個系統性偏大的量當成無偏估計，結果會被拉向偏差大的那一側。
- 把 RTT 當不等式（阿漠的實心圓盤），只要光速這條物理定律沒破，約束就一定成立。

排隊延遲每次都不同，所以取多次量測的**最小值**（吹三次取最快）來逼近 $\tau\_{\text{queue}} \to 0$。這是所有延遲量測的標準作法。

純光速的上界叫 **baseline**。它保證正確，但非常鬆：跨洋路由的 $\gamma$ 常常是 1.5 到 2，最後一哩可能就吃掉好幾毫秒，相當於好幾百公里的誤差。

#### 4. Bestline：每個地標自己的那條繩

CBG 的關鍵貢獻是讓**每個地標 $L\_i$ 用其他地標校準自己**。地標之間的真實距離 $g\_{ij}$ 已知，延遲 $\delta\_{ij}$ 可量，畫成散佈圖後，找一條直線 $\delta = m\_i g + b\_i$，使它：

- 位在所有校準點的**下方**（不能壓到任何一根木樁）；
- 斜率不小於 baseline 斜率 $m\_0 = 2/v$（不能比光快）；
- 在上面兩個條件下**最貼近**所有點。

這是一個只有兩個變數的線性規劃：

$$
\min\_{m\_i, b\_i} \sum\_{j \ne i} \left(\delta\_{ij} - m\_i g\_{ij} - b\_i\right)
\quad \text{s.t.} \quad
m\_i g\_{ij} + b\_i \le \delta\_{ij}\ \ \forall j, \qquad m\_i \ge m\_0, \qquad b\_i \ge 0
$$

解出來的 $b\_i$ 是截距，吸收了「距離為零時也要付的延遲」，也就是 Roughly Here 畫面上的 Local delay；$m\_i$ 是這個地標往外看出去的平均繞路程度（東邊峽谷那座台的繩很陡）。目標的最小延遲 $\delta\_i$ 換算成半徑：

$$
\hat r\_i = \frac{\delta\_i - b\_i}{m\_i}
$$

因為 bestline 貼在所有校準點的下方，對**校準過的方向**來說，這個半徑仍然是保守的上界；它只是比 baseline 緊得多。

#### 5. 交集、重心與面積

目標的可行區域是

$$
\mathcal{R} = \bigcap\_{i=1}^{K} B\left(L\_i, \hat r\_i\right)
$$

平面上圓盤是凸集，交集仍然是凸集（在球面上則是球冠的交集）。CBG 取 $\mathcal{R}$ 的**重心**當點估計，並把 $\mathcal{R}$ 的**面積**當作信心指標：面積小就代表這次定得很準，面積大就該少信一點。這正是阿漠量了量重疊區大小，再決定派三隊騎兵的道理。

#### 6. 我實際跑了一下

為了讓故事裡「七分之一」不是編的，我寫了一個平面玩具模擬（4000×4000 km 的區域，25 個地標，200 個隨機目標）：每個地標有自己的繞路因子（1.2–2.0，每次再抖動 ±15%）與接取延遲（1–6 ms），目標的接取延遲 0.5–8 ms，排隊延遲服從平均 4 ms 的指數分布，每對量 5 次取最小值。bestline 用 `scipy.optimize.linprog` 解上面那個 LP。

| 方法 | 中位數誤差 | 90 百分位誤差 | 可行區面積中位數 |
|---|---|---|---|
| 宰相法：把 baseline 距離當等式做最小平方 | 1873 km | 2416 km | （無） |
| 阿漠法：baseline 圓盤交集取重心 | 210 km | 683 km | 約 328 萬 km² |
| CBG：bestline 圓盤交集取重心 | **125 km** | **480 km** | **約 43 萬 km²** |

bestline 把可行區面積縮到 baseline 的大約 **1/7.7**，誤差也降了四成。宰相法慘敗的原因跟故事一樣：每個距離都系統性偏大，硬解等式會被推到地標包圍圈之外。

但模擬也老實地顯示了第五幕的問題：200 次中有 **19 次**（9.5%）真實目標落在至少一個 bestline 圓盤**外面**，其中 1 次交集甚至是空的。bestline 是從地標之間的路徑學來的，目標方向的路徑如果比校準過的路徑都直，上界就被「拉太緊」了。CBG 的原論文也承認 bestline 不是硬保證；實務上的處理就是第五幕的做法：交集為空時，逐步把半徑往 baseline 放鬆，直到交集非空。

#### 7. 後續發展與攻防

- **Octant**（Wong、Stoyanov、Sirer，NSDI 2007）同時使用**正約束**（一定在這圈內）與**負約束**（一定不在這圈內），用 Bézier 曲線描述區域邊界，可以畫出非凸、甚至不連通的區域。
- **TBG**（Katz-Bassett 等，IMC 2006）把 traceroute 上的路由器也當成未知點一起解，用網路拓撲減少繞路造成的鬆弛。
- **Spotter**（Laki 等，2011）改用機率模型描述延遲和距離的關係，輸出的是一張可能性分布圖。Roughly Here 畫面上的「暖色光暈＋白色硬圈」就是這種**硬約束＋機率模型**的混合。
- **攻擊面**：Gill、Ganjali、Wong、Lie 在〈Dude, where's that IP?〉（USENIX Security 2010）指出，目標可以**選擇性地延遲**對某些地標的回應。延遲只能加不能減，所以目標沒辦法讓自己看起來更近，但可以讓某些圓盤變大，把重心推往它想要的方向。單向誤差是 CBG 正確性的基礎，也是它被操控的入口。

---

### 隱喻對照表

| 故事 | 技術概念 |
|---|---|
| 沙暴、看不見的鹽隊 | 位置未知的目標主機（target IP） |
| 十二座烽台、銅版地圖上的位置 | 位置已知的地標（landmarks / vantage points） |
| 吹角、擊鼓回應 | 探測封包與回應（ping / TCP / HTTP 請求） |
| 沙漏的刻數 | 往返延遲 RTT |
| 風神律：一刻跑不過十里 | 光纖中的光速上限（約 200 km/ms） |
| 來回所以只算五里 | RTT 要除以二換成單程距離 |
| 宰相畫的圓圈與「最近的一點」 | 把延遲當等式的 multilateration / 最小平方法 |
| 死亡流沙 | 系統性偏差造成的離譜估計 |
| 「它只告訴你不可能比這更遠」 | 延遲是距離的**上界**而非估計 |
| 峽谷繞路 | 路由繞行（circuitous routing），$\gamma \ge 1$ |
| 鼓手醒來、守台人按沙漏前那一愣 | 處理延遲、最後一哩接取延遲 |
| 鼓手打瞌睡 | 排隊延遲（queueing delay） |
| 吹三次留最快的一次 | 取多次量測的最小 RTT |
| 實心圓盤，不是圓圈 | 約束 $d \le \hat r\_i$ |
| 十二個盤子疊在一起 | 可行區域 $\mathcal{R} = \bigcap\_i B(L\_i, \hat r\_i)$ |
| 只用風神律的大重疊區 | baseline 約束：正確但很鬆 |
| 烽台互吹、沙盤上的木樁 | 地標間校準：$(g\_{ij}, \delta\_{ij})$ 散佈圖 |
| 繩子要在所有木樁下面 | bestline 約束 $m\_i g\_{ij} + b\_i \le \delta\_{ij}$ |
| 繩子不能比風神律更平 | $m\_i \ge m\_0$（不能比光快） |
| 盡量貼近所有木樁 | 最小化總殘差的線性規劃 |
| 繩子起點離地的高度 | 截距 $b\_i$（Roughly Here 的 Local delay） |
| 東邊台的陡繩、北邊台的平繩 | 每個地標各自的斜率 $m\_i$ |
| 重疊區縮成七分之一 | 模擬中面積降到約 1/7.7 |
| 筆直風廊讓盤子太小 | 目標方向比校準路徑更直，bestline 上界失效 |
| 沒有任何地方被十二個盤子都蓋到 | 交集為空（infeasible） |
| 把最緊的繩往風神律放鬆 | 逐步把半徑放鬆回 baseline 直到可行 |
| 在重疊區正中央插旗 | 取交集重心當點估計 |
| 量重疊區多大決定派幾隊 | 以區域面積作為信心指標 |
| 阿麥刻在石牆上的四句話 | CBG 的完整演算法 |

---

### 結語：把「不可能」疊起來

宰相跟阿漠用的是同一批沙漏、同一條風神律，差別只在一個觀念：**有偏差的量測，不要硬當答案，要當邊界。**誤差只往一個方向跑的時候，「不可能」比「大概是」可靠得多。把每一個「不可能」疊在一起，剩下的就是答案，剩下的範圍有多大也順便告訴你該有多少信心。

這也提醒我們隱私的另一面：就算不給 GPS、不洩漏 IP 資料庫裡的資訊，光是**回應得多快**，物理定律就已經替你報了位置。

---

### 今日十大技術新聞（Firecrawl 調研，Hacker News 首頁，2026-12-27 擷取）

依首頁前十名排序，標題照原文列出，不代表本站立場。

1. [Frontier AI arrives in laptop-sized open models approximately 11 months later](https://epoch.ai/data-insights/laptop-open-models-eci-gap)（epoch.ai）
2. [Is buffer overflow detection already clean in Qwen3-32B?](https://www.lesswrong.com/posts/iq55dAWX7m2EYP6SZ/is-buffer-overflow-detection-already-clean-in-qwen3-32b)（lesswrong.com）
3. [UK Pirate Radio – Archive of British pirate radio stations](https://ukpirateradio.co.uk/)（ukpirateradio.co.uk）
4. [Pill designed to remove radioactive metals well tolerated in first human trial](https://www.michiganmedicine.org/health-lab/pill-designed-remove-radioactive-metals-well-tolerated-first-human-trial)（michiganmedicine.org）
5. [Tell HN: Everyone is building something and no one is using anything](https://news.ycombinator.com/item?id=51061881)（news.ycombinator.com）
6. [C/C++: Faster Than Light Compiler](https://rysana.com/ftlc)（rysana.com）
7. [The Art of the Holzhausen](https://slate.com/life/2026/01/holzhausen-woodpile-stack-house-german-scandinavian.html)（slate.com）
8. [State of Obsidian 2026](https://obsidian.md/2026/)（obsidian.md）
9. [Proxmox VE flaw lets container console users run commands as root on the host](https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root)（stepsecurity.io）
10. [Pebble mosaic found at the school where Aristotle taught Alexander the Great](https://archaeologymag.com/2026/12/pebble-mosaic-found-at-the-school-mieza-greece/)（archaeologymag.com）

**本篇概念來源**：首頁第 14 名 [Roughly Here: Finds where you are from network delay alone](https://roughlyhere.com/)（roughlyhere.com，188 分、85 則留言）。前十名裡沒有適合講成研究生概念、又還沒寫過的題材，所以往下多看了幾名；第 3、7、10 名也不是技術新聞。

**參考文獻**

- B. Gueye, A. Ziviani, M. Crovella, S. Fdida. *Constraint-Based Geolocation of Internet Hosts.* ACM IMC 2004；IEEE/ACM Transactions on Networking 14(6), 2006.
- V. N. Padmanabhan, L. Subramanian. *An Investigation of Geographic Mapping Techniques for Internet Hosts.* ACM SIGCOMM 2001.
- E. Katz-Bassett et al. *Towards IP Geolocation Using Delay and Topology Measurements.* ACM IMC 2006.
- B. Wong, I. Stoyanov, E. G. Sirer. *Octant: A Comprehensive Framework for the Geolocalization of Internet Hosts.* USENIX NSDI 2007.
- S. Laki et al. *Spotter: A Model Based Active Geolocation Service.* IEEE INFOCOM 2011.
- P. Gill, Y. Ganjali, B. Wong, D. Lie. *Dude, where's that IP? Circumventing Measurement-based IP Geolocation.* USENIX Security 2010.
