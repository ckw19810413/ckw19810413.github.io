---
title: "研究生知識寓言：契印湖上的島與橋"
date: 2026-12-23T08:00:00+08:00
slug: "seal-lake-islands-bridges-fable"
draft: false
math: true
tags: ["寓言", "作業系統安全", "能力系統", "形式化驗證", "研究生知識"]
categories: ["技術寓言"]
---

> 本文靈感來自今日的十大技術新聞（2026-12-23 早上用 Firecrawl 擷取，完整清單附在文末）。故事裡藏著一個研究生程度的概念，請先別往下捲，跟著故事讀到最後再揭曉。

---

### 第一幕：契印湖

契印城不在陸地上，它散落在一座湖裡。大大小小幾十座島，有的住人，有的只放東西。

城裡不用鎖，只用印。每一扇門、每一口箱子、每一個人，身上都對應著一疊木印。你手上若有某口箱子的「讀」印，就能打開看；有「寫」印，就能往裡放字條。印是可以照刻的：一方印，拿去給刻工，就能刻出一模一樣的一方。

真正讓契印城與眾不同的，是另外四種印。城規寫在湖心碑上，只有四條：

- **取**：你若對某人或某口箱子持有「取」印，就可以把對方身上的任何一方印，照刻一份收進自己懷裡。
- **授**：你若對某人或某口箱子持有「授」印，就可以把你懷裡的任何一方印，照刻一份塞給對方。
- **造**：你可以造一口新的空箱子，並且對它刻上任何你想要的印。
- **去**：你可以毀掉自己懷裡的任何一方印。

碑的最下方還有一行小字：**只有人能動手，箱子不會。**

箱子裡可以放印，但箱子自己不會去取、不會去授。

### 第二幕：玄匣

城的命脈是一口放在內島最深處的玄匣，裡面是城主的總印。誰對玄匣有「讀」印，誰就能看見總印的紋路，從此可以冒充城主。

全城只有一個人持有玄匣的讀印：守匣人老甄。

這一年冬天，城主決定開放外島給外鄉商隊過冬。外島與內島之間隔著一道淺水，渡口立著一口申冤箱：外鄉人在城裡遇到麻煩，就寫字條投進去；內島的門房阿九每天早上把字條取出來，看看誰需要幫忙。

城主只交代了一句話：「外鄉人，永遠不許碰到玄匣的讀印。」

### 第三幕：帳房的清點

這件事交給了城裡最老的帳房，錢先生。

錢先生做事一絲不苟。他把全城每個人懷裡的印一方一方抄進帳冊，抄了整整三天，然後翻到外鄉人那幾頁，逐行看過。

「外鄉人身上，沒有一方是玄匣的讀印。」他向城主回報，「連一方跟內島有關的印都沒有，只有申冤箱的印。」

「申冤箱的什麼印？」城主問。

錢先生翻了一下：「當初造箱子的工匠圖省事，給了外鄉人整套印：讀、寫、取、授都有。不過不要緊，外鄉人能做的，只是往箱子裡**授**東西。阿九對箱子只有**取**印，只能從箱子裡往外**取**。所有的箭頭，都是從外鄉人指向箱子、再從箱子指向阿九，一路往內島流。沒有任何一條箭頭是往外指的。」

城主點點頭，正要散朝，站在錢先生身後研墨的小學徒阿砂舉起了手。

### 第四幕：沙盤

「先生，」阿砂說，「湖心碑旁邊還刻著一條城規的註解，您抄帳冊時可能沒看到。」

「什麼註解？」

「『推算印的去向時，要假定每一個能動手的人都會動手。』」

錢先生皺眉：「阿九是老實人。」

「我知道。」阿砂說，「可是註解說的不是阿九老不老實，是說**我們只算能不能，不算會不會**。老實人也會糊塗，也會被收買。帳房只要算出『有一條路』，就該當作那條路會被走過。」

他蹲下來，在院子裡的沙地上畫了一張圖。每個人畫成一個實心的圓點，每口箱子畫成一個空心圈，懷裡的每一方印畫成一條從持有者指向對象的箭頭，箭頭上寫著印的名字。

外鄉人 ●──授──▶ ○ 申冤箱 ◀──取── ● 阿九

「先生說得對，箭頭都是往內指的。」阿砂說，「可是先生漏了第三條城規：**造**。」

他在外鄉人旁邊又畫了一個小小的空心圈。

「第一步：外鄉人造一口新的小木盒。因為是他造的，他可以對小木盒刻上任何印，他刻了『取』和『授』。

「第二步：外鄉人對申冤箱有授印，他懷裡又有小木盒的授印。所以他可以把『小木盒的授印』照刻一份，塞進申冤箱。

「第三步：阿九每天早上從申冤箱取字條。他對申冤箱有取印，申冤箱身上有『小木盒的授印』，所以阿九可以把這方印取出來，收進懷裡。

「第四步：現在阿九對小木盒有授印了。他懷裡的任何一方印，都可以照刻一份塞進小木盒。

「第五步：外鄉人對小木盒有取印。小木盒裡出現了什麼，他就能拿走什麼。」

阿砂抬頭：「整條路上，外鄉人只用了**授**，阿九只用了**取**，跟先生說的一模一樣。可是東西是從阿九流到外鄉人手上的，**逆著**箭頭。」

錢先生盯著沙盤看了很久：「只要能造新盒子，箭頭的方向就不算數了？」

「在取和授之間不算數。」阿砂說，「一條取或授的線，只要兩頭都是人，或者像這樣中間只隔一口箱子、形狀對了，印就能往兩個方向流。造一個新盒子，就能把單行道變成雙向道。」

### 第五幕：內島

「但阿九懷裡沒有玄匣的讀印。」錢先生說，「他只是門房。」

阿砂又畫了一筆：阿九 ●──授──▶ ● 老甄。

「阿九每天要把需要處理的字條轉給老甄，所以他對老甄有授印。老甄 ●──讀──▶ ○ 玄匣。」

他把阿九和老甄圈在一起，畫成一座小島。

「人和人之間，只要有取或授的線連著（不管方向），就像住在同一座島上。島上任何一個人懷裡有的印，島上每一個人最後都可以有。所以在算帳的時候，老甄有的，就等於阿九有的。

「外鄉人住在外島，阿九住在內島，兩座島之間本來沒有路。是申冤箱上那方『授』印，加上阿九的『取』印，在兩座島之間架了一座**橋**。」

他畫完最後一筆，從外鄉人沿著線一路走到玄匣：外鄉人、申冤箱、阿九、老甄、玄匣。

「玄匣的讀印，外鄉人拿得到。」

### 第六幕：國師的質疑

城主召來了國師。國師年紀很大，聽完之後只問了阿砂一件事：

「你怎麼知道你畫完了？城裡幾千方印，每一方都可以照刻、可以塞進新盒子，盒子又可以造盒子。這張圖可以無窮無盡地長下去。我年輕時，先代國師試過替**任意**一套城規寫一本『推印術』，想讓帳房對任何城規都能回答『某方印會不會落到某人手上』。他最後證明了這本書寫不出來：只要城規可以任意自訂，這個問題就跟『猜一台機關最後會不會停下』一樣，沒有一套方法能回答所有情況。」

「先代國師面對的是任意的城規。」阿砂說，「契印城的碑上只有四條。四條規則夠窄，窄到不用真的去推演每一步，只要看圖的形狀就好。」

他把方法說了出來：

「第一，把所有用取或授連在一起的人圈成島。不用管箭頭方向。

「第二，看島和島之間有沒有橋。橋只有四種長相：一路順著取過去；一路逆著取回來；先順著取幾段、中間一個授、再逆著取幾段；或者先順著取幾段、中間一個逆著的授、再逆著取幾段。除了這四種，其他的線都不算橋。

「第三，看兩頭的渡口：想拿印的人，如果自己不是島上的人，要有一座島能順著取幾段、最後用一個授把印遞給他；被拿的那方印，它的持有者如果不是島上的人，要有一座島能順著取幾段走到他。

「三件事都成立，那方印就流得過去；有一件不成立，城規怎麼用都不可能流過去。這只要把沙盤從頭到尾掃一遍，一炷香都用不到。」

國師沉默了一會兒：「也就是說，這四條規則窄到，『會不會洩漏』這種本來無解的問題，變成了一個看圖連不連得通的問題。」

「是。」阿砂說，「而且您不必相信我推演得對。您只要相信這張圖畫得對。」

### 第七幕：去掉一方印

修法很簡單。

城主下令，申冤箱上外鄉人的那一套印，用「去」毀掉了授和取，只留下讀和寫。外鄉人仍然可以投字條，阿九仍然可以取字條。字條是字，不是印。

阿砂重新畫沙盤。外鄉人到申冤箱的線上只剩一個「寫」字，不是取也不是授，於是那座橋斷了。外島和內島之間，再也找不到四種長相裡的任何一種。

但他沒有停下來。他把城規一條一條往沙盤上套，凡是能多畫出一條新線的就畫上去，畫完再套一遍，直到套完一整輪都畫不出任何新線為止。這時候沙盤上出現的每一條線，就是城裡「最壞情況下可能出現」的全部的印。他在這張畫滿了的圖上找，外鄉人到玄匣之間，沒有讀。

最後，他在帳冊最後一頁加了一條規矩：「以後誰要是把申冤箱的印改回整套，這一頁的推算就要重做，做不過就不許開渡口。」

### 第八幕：碑上的名字

開春之後，城主讓人在湖心碑的背面刻上阿砂的推算法。刻工問這套方法叫什麼名字。

阿砂想了想：「它其實不在乎印叫什麼，讀、寫、總印都一樣。它只在乎兩種印：能把別人的東西拿過來的**取**，和能把自己的東西遞出去的**授**。整座城的權力會流到哪裡，全看這兩種線怎麼連。」

於是碑的背面刻了四個字。

翻成我們今天的說法，叫做——

**取授保護模型（Take-Grant Protection Model）**。

---

### 真相揭曉：概念解析

今天 Hacker News 首頁第 9 名是 **VioletOS**：一套建在 **seL4** 微核心上的手機作業系統，不用 Android，也不用 Linux。官網一句標語是「mathematically verifiable」。專案裡有一個工具 `tools/cap_verify`，它解析實際出貨的 C 原始碼，抽出所有 seL4 capability 的發放操作（`CNode_Mint`、`CNode_Copy`、`ARM_Page_Map`……），再依照 seL4 的存取控制規則計算**權限傳播的最小不動點**。README 寫的是 *Take-Grant semantics*，對應 seL4 形式化證明 `l4v` 中 `Access.thy` 的規則。

這個工具找到過一個真實的 bug：監督者在 `procmgr_setup()` 裡把 `fault_ep`（錯誤回報用的 IPC endpoint）以 `seL4_AllRights` 發給了程序管理器和不受信任的 runtime，其中多了一個 **Grant** 權限。修正方式是改用削減過的權限（`Write | GrantReply`，不含 `Grant`），並加了一個 mutation 測試：只要有人改回 `AllRights`，「不可跨越不受信任邊界走私 capability」這條定理就會失敗。

故事裡的申冤箱就是 `fault_ep`，那方多出來的「授」印就是那個 Grant bit。這篇要回答的是：**為什麼多一個 Grant 就危險、要怎麼在不窮舉所有執行的前提下，判斷權限會不會漏出去？**

#### 1. 保護圖

Take-Grant 模型（Jones、Lipton、Snyder，1976）把一個系統的權限狀態畫成一張有向圖 $G$：

- 頂點分成**主體**（subject，會動手的行程，故事裡的人，畫成 ●）和**客體**（object，被動的資源，故事裡的箱子，畫成 ○）。
- 邊 $x \xrightarrow{\alpha} y$ 表示 $x$ 對 $y$ 持有權限集合 $\alpha$。權限包含一般權限（$r$、$w$……）與兩個特殊權限 $t$（take）和 $g$（grant）。

狀態轉移有四條**法理規則**（de jure rules），設 $x$ 為主體、$\beta \subseteq \alpha$：

1. **take**：若 $x \xrightarrow{t} y$ 且 $y \xrightarrow{\alpha} z$，則可新增 $x \xrightarrow{\beta} z$。
2. **grant**：若 $x \xrightarrow{g} y$ 且 $x \xrightarrow{\alpha} z$，則可新增 $y \xrightarrow{\beta} z$。
3. **create**：$x$ 可新增一個頂點 $v$ 與邊 $x \xrightarrow{\beta} v$，$\beta$ 任選。
4. **remove**：$x$ 可從自己的邊上刪去任意權限。

只有主體能套用規則，這就是湖心碑最後那行小字。

#### 2. 要回答的問題：can•share

$$
\text{can}\bullet\text{share}(\alpha, x, y, G\_0) \iff \exists  G\_0 \vdash^{\ast} G\_n  :  (x \xrightarrow{\alpha} y) \in G\_n .
$$

注意這裡的存在量詞：只要**存在**一串合法規則讓 $x$ 拿到權限就算數，不管中間的主體願不願意配合。這就是「假定每一個能動手的人都會動手」。這是一個保守上界：模型說「不可能」，那就真的不可能；模型說「可能」，代表只要系統裡有人糊塗、被入侵或被收買，就會發生。對安全分析來說，這正是想要的方向。

（remove 只會減少權限，所以分析 can•share 時可以忽略它，結果仍然是 sound 的。）

#### 3. 關鍵引理：取授邊沒有方向

錢先生的直覺是「箭頭都指向內，權限只會往內流」。Take-Grant 最反直覺的地方是：**在兩個主體之間，一條 $t$ 邊或 $g$ 邊都能讓權限雙向流動。**

**$g$ 邊逆流**：設 $x \xrightarrow{g} y$，$y$ 持有 $y \xrightarrow{\alpha} z$，想讓 $x$ 得到 $\alpha$：

1. $x$ create 新頂點 $v$，邊 $x \xrightarrow{t,g} v$；
2. $x$ 對 $y$ grant「對 $v$ 的 $g$」：得到 $y \xrightarrow{g} v$；
3. $y$ 對 $v$ grant「對 $z$ 的 $\alpha$」：得到 $v \xrightarrow{\alpha} z$；
4. $x$ 從 $v$ take：得到 $x \xrightarrow{\alpha} z$。

**$t$ 邊逆流**：設 $x \xrightarrow{t} y$，$x$ 持有 $x \xrightarrow{\alpha} z$，想讓 $y$ 得到 $\alpha$：

1. $y$ create $v$，邊 $y \xrightarrow{t,g} v$；
2. $x$ 從 $y$ take「對 $v$ 的 $g$」：得到 $x \xrightarrow{g} v$；
3. $x$ 對 $v$ grant「對 $z$ 的 $\alpha$」：得到 $v \xrightarrow{\alpha} z$；
4. $y$ 從 $v$ take：得到 $y \xrightarrow{\alpha} z$。

關鍵都在 **create**：新造的頂點當中轉站，把單向的邊變成雙向。故事第四幕的五個步驟，就是這個引理的「中間隔一個客體」版本：外鄉人 $X \xrightarrow{g} B$，阿九 $M \xrightarrow{t} B$，路徑的字是 $\overrightarrow{g} \overleftarrow{t}$。

#### 4. 島、橋與渡口：線性時間判定定理

把「不管方向的 $t/g$ 路徑」稱為 **tg-path**。定義：

- **島（island）**：只由主體構成、彼此以 tg-path 相連的極大子圖。由引理可知，島上任一主體持有的權限，島上所有主體都能取得。
- **橋（bridge）**：兩個主體之間的一條 tg-path（中間可以經過客體），它的字屬於
  $$
  \overrightarrow{t}^{\ast},\quad \overleftarrow{t}^{\ast},\quad \overrightarrow{t}^{\ast} \overrightarrow{g} \overleftarrow{t}^{\ast},\quad \overrightarrow{t}^{\ast} \overleftarrow{g} \overleftarrow{t}^{\ast}
  $$
  四種之一。這就是阿砂說的「橋只有四種長相」。
- **起始跨越（initially spans）**：主體 $x'$ 到 $x$ 有一條字屬於 $\overrightarrow{t}^{\ast} \overrightarrow{g}$ 的 tg-path（或 $x' = x$），表示 $x'$ 能把權限遞給 $x$。
- **終端跨越（terminally spans）**：主體 $s'$ 到 $s$ 有一條字屬於 $\overrightarrow{t}^{\ast}$ 的 tg-path（或 $s' = s$），表示 $s'$ 能從 $s$ 拿到權限。

**定理（Jones–Lipton–Snyder 1976；Lipton–Snyder 1977）**：$\text{can}\bullet\text{share}(\alpha, x, y, G\_0)$ 成立，當且僅當存在頂點 $s$ 使 $G\_0$ 中有 $s \xrightarrow{\alpha} y$，且同時有：

1. 某主體 $x'$ 等於 $x$ 或起始跨越到 $x$；
2. 某主體 $s'$ 等於 $s$ 或終端跨越到 $s$；
3. 存在島 $I\_1, \dots, I\_n$，$x' \in I\_1$，$s' \in I\_n$，且每對相鄰的 $I\_j, I\_{j+1}$ 之間有橋。

若所有頂點都是主體，條件化簡為：存在 $s \xrightarrow{\alpha} y$，且 $x$ 與 $s$ 之間有 tg-path。

每個條件都只是圖上的連通性與正規語言比對，總共能在**圖大小的線性時間**內判定。故事裡，令老甄為 $S$、玄匣為 $Y$：$X$ 自成一島，$\lbrace M, S \rbrace$ 是一島，$X \xrightarrow{g} B \xleftarrow{t} M$ 是 $\overrightarrow{g} \overleftarrow{t}$ 形的橋，$S \xrightarrow{r} Y$，三個條件都成立。

#### 5. 為什麼這件事不平凡：HRU 的不可判定性

國師提到的「先代國師」是 Harrison、Ruzzo、Ullman（1976）。他們研究一般的存取矩陣模型：命令可以任意組合「若矩陣中有某些權限，則新增／刪除權限、建立主體或客體」。他們證明了**安全性問題**（某個權限會不會洩漏到某個格子）在一般情況下**不可判定**，因為可以把圖靈機的帶子編碼進矩陣，洩漏等價於停機。只有「單一操作命令」（mono-operational）等受限版本才可判定。

Take-Grant 的價值在於：它是一個表達力足以描述真實 capability 系統（能複製、能委派、能建立新物件）的模型，安全性問題卻能在線性時間內判定。HRU 說一般情況無解，Take-Grant 展示了只要把傳播規則限制成 take 與 grant，問題就落進可解的範圍，也就是阿砂說的「規則夠窄，看圖的形狀就好」。

#### 6. 再進一步：can•steal 與共謀

can•share 假設持有權限的人可以配合。若要問「$x$ 能不能在**沒有任何原持有者主動 grant** 的情況下拿到 $\alpha$」，就是 Snyder（1981）的 **can•steal**。結論大致是：$x$（或能起始跨越到 $x$ 的主體 $x'$）必須能 can•share 到某個持有者 $s$ 的 **take** 權，也就是偷竊必須經過一條 take 路徑。Snyder 也給出了完成一次分享**最少需要幾個主體共謀**的演算法，等於在島與橋的圖上找最短路。這讓「這個漏洞要收買幾個人」可以定量計算。

#### 7. 回到今天的新聞：seL4 與 VioletOS 的 cap_verify

seL4 的存取控制並不是字面上的 Take-Grant：它有 badge、reply capability、Untyped 記憶體的 retype、CNode 的 copy/mint/move。但它的證明（Elkaduwe、Klein、Elphinstone 2008 的 verified protection model；Sewell 等人 2011 的「seL4 Enforces Integrity」）在精神上延續了 Take-Grant：**把權限分佈抽象成一張圖，證明核心的每個操作都不會讓圖長出規則以外的邊**，於是系統層面的隔離可以在圖上推理。

`cap_verify` 的傳播規則幾乎可以逐條對回本文：

| cap_verify 規則 | 意義 | 對應 Take-Grant |
|---|---|---|
| P1a `IPC-Grant-Send` | 對 endpoint 有 `Write + Grant` 的一方，可把 capability 傳給持 `Read` 的一方 | grant 經過客體；配上對方的接收端，就是 $\overrightarrow{g} \overleftarrow{t}$ 形的橋 |
| `GrantReply` 不含 `Grant` | 只傳資料，不傳 capability | 只剩 $w$ 邊，不構成 tg-path |
| P2a `CNode-Take` | 能讀別人的 CNode，就能取得其中的 cap | take |
| P2b `CNode-Insert` | 能寫別人的 CNode，就能放入 cap | grant |
| P3 `TCB-Control` | 控制別人的執行緒，就繼承其權限 | 主體之間的 tg 連通（同島） |

`compute_authority_closure()` 計算的「最小不動點」，就是第七幕阿砂把規則一輪輪套到畫不出新線為止。Theorem D（不受信任邊界上的 endpoint 都不帶 Grant）本質上是在說：**外島與內島之間不存在橋**。那個 `fault_ep` 的 `seL4_AllRights`，就是申冤箱上工匠圖省事給的整套印。

README 也老實列出了剩下的信任假設：root task 正確執行 `wire()`、DMA 隔離仰賴 bootloader 設定的 SMMU、受信任服務本身的邏輯正確，而且這個 8 核 AArch64、開了 SMC、打了三個本地 patch 的組態，不在上游 seL4 證明涵蓋的範圍內。對應到故事，就是國師說的「您只要相信這張圖畫得對」：模型保證的是圖上的推理，圖本身是否忠實反映機器，是另一層要驗證的事。

#### 8. 這個模型的邊界

- **權限 ≠ 資訊**：Take-Grant 的法理規則管的是「誰能拿到權限」。字條上的內容透過讀寫流動，屬於事實規則（de facto rules：post、pass、spy、find）或資訊流控制的範疇。阿九可以把玄匣總印的紋路**抄在字條上**投出去，這不需要任何一方印。所以 seL4 另外有 information-flow 的非干擾證明（Murray 等人 2013），VioletOS 的 README 也把「受信任服務的解密／降密邏輯」列為另外驗證的項目。
- **保守上界**：can•share 為真不代表一定會被利用，只代表模型擋不住。實務上會再搭配「哪些主體可信」的假設來縮小範圍。
- **撤銷不好表達**：remove 只能刪自己的邊。真實系統的 revocation（seL4 的 capability derivation tree）需要額外建模。

---

### 隱喻與技術對應表

| 故事裡 | 技術上 |
|---|---|
| 契印城、湖上的島群 | 一個 capability 系統的保護狀態 |
| 人（●，會動手） | 主體 subject：行程、執行緒、元件 |
| 箱子（○，不會動手） | 客體 object：endpoint、記憶體頁、CNode 等資源 |
| 懷裡的一方印 | 一條有向邊 $x \xrightarrow{\alpha} y$，即一個 capability |
| 照刻一份印 | capability 可以複製（copy/mint），而且可以削減權限 |
| 取、授、造、去 | take、grant、create、remove 四條法理規則 |
| 「只有人能動手，箱子不會」 | 只有主體能套用規則 |
| 玄匣與總印 | 最敏感的資源，例如 VioletOS 的 `FG_PA_ROOT_KEY` |
| 守匣人老甄 | 合法持有敏感權限的受信任服務（如 STORAGE） |
| 外鄉人、外島 | 不受信任的 app／runtime（`OPEN_APP`、`OPEN_RT`） |
| 申冤箱 | 錯誤回報 endpoint `fault_ep` |
| 工匠圖省事給的整套印 | `seL4_AllRights`，多出來的 Grant bit |
| 錢先生逐頁清點帳冊 | 只檢查直接持有的權限（存取矩陣的一列），忽略傳遞閉包 |
| 「假定每個能動手的人都會動手」 | can•share 的存在量詞：最壞情況、保守上界 |
| 小木盒 | create 出的中轉頂點，讓 tg 邊雙向化 |
| 逆著箭頭流的印 | 「取授邊沒有方向」引理 |
| 同一座島 | island：tg 連通的主體集合，權限在其中可自由共享 |
| 四種長相的橋 | bridge：字屬於四種正規語言之一的 tg-path |
| 兩頭的渡口 | initially spans／terminally spans |
| 一炷香掃完沙盤 | 線性時間判定演算法 |
| 先代國師寫不出的推印術 | HRU 1976：一般存取矩陣安全性不可判定 |
| 「去」掉授印，只留讀寫 | 權限削減（attenuation）：`Write \| GrantReply` 不含 Grant |
| 套到畫不出新線為止 | 權限閉包的最小不動點（`compute_authority_closure()`） |
| 帳冊最後一頁的規矩 | mutation 回歸測試：改回 AllRights 就讓 Theorem D 失敗 |
| 「只要相信這張圖畫得對」 | 剩餘信任假設：root task、SMMU、核心組態是否在證明範圍內 |
| 字條是字，不是印 | 資訊流 vs. 權限流：Take-Grant 管不到抄在字條上的內容 |

---

### 結語：危險的不是你給了什麼，而是它能長成什麼

錢先生沒有算錯任何一行帳。外鄉人身上確實沒有玄匣的讀印。他錯在把「現在持有什麼」當成「最後能持有什麼」。在一個能複製、能委派、能建立新東西的系統裡，安全性是整張圖在規則下的**閉包**，不是某一列帳目的屬性。

Take-Grant 漂亮的地方在於，這個閉包不用真的推演出來。只要規則夠窄，就能從圖的形狀直接讀出答案：島在哪裡、橋長什麼樣子、渡口通不通。seL4 這一路的形式化工作，加上 VioletOS 這種把閉包計算接進 CI 的工具，做的是同一件事：讓「外鄉人拿不到總印」從一句承諾，變成一個每次 commit 都會重新檢查的定理。

---

### 今日十大技術新聞（Firecrawl 調研，Hacker News 首頁，2026-12-23 擷取）

依首頁前十名排序。標題照原文列出，不代表本站立場。

1. [Starship Caught](https://www.space.com/news/live/spacex-starship-flight-16-live-updates-december-22-2026-starship-launch-double-landing-attempt)（space.com）
2. [OpenRouter Introduces "Verified ZDR"](https://openrouter.ai/blog/announcements/verified-zdr/)（openrouter.ai）
3. [Mistral Discovery: Frontier AI in the hands of scientists](https://mistral.ai/news/mistral-discovery/)（mistral.ai）
4. [Tell HN: Upvote interesting stories on /newest](https://news.ycombinator.com/item?id=51008888)（news.ycombinator.com）
5. [I do not consent to be governed by AI corporations](https://humanparadox.org/i-do-not-consent-to-be-governed-by-ai-corporations/)（humanparadox.org）
6. [New York governor vetoes threat to the open web](https://www.eff.org/deeplinks/2026/12/victory-ny-gov-hochul-vetoes-threat-open-web)（eff.org）
7. [Mistral launching new Max-Tier: $1.8k in Vibe usage](https://mistral.ai/pricing/)（mistral.ai）
8. [Google got Gemini back to the frontier](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson/)（blog.google）
9. **[VioletOS: Smartphone operating system built on the seL4 microkernel](https://tellviolet.com/)（tellviolet.com）← 本篇寓言的出發點**
10. [Linux on Apple Silicon M1-M6](https://aurorasilicon.org/)（aurorasilicon.org）

### 參考資料

- VioletOS, *tools/cap_verify: seL4 Capability-Graph & Authority-Confinement Verifier*. <https://github.com/Immortal-Protocols/VioletOS/blob/main/tools/cap_verify/README.md>
- VioletOS 官網：<https://tellviolet.com/>
- A. K. Jones, R. J. Lipton, L. Snyder, *A Linear Time Algorithm for Deciding Security*, FOCS 1976.
- R. J. Lipton, L. Snyder, *A Linear Time Algorithm for Deciding Subject Security*, Journal of the ACM 24(3), 1977.
- L. Snyder, *Theft and Conspiracy in the Take-Grant Protection Model*, Journal of Computer and System Sciences 23(3), 1981.
- M. A. Harrison, W. L. Ruzzo, J. D. Ullman, *Protection in Operating Systems*, Communications of the ACM 19(8), 1976.
- M. Bishop, *Computer Security: Art and Science*, 2nd ed., Addison-Wesley, 2018, ch. 3（Take-Grant 的島、橋、跨越定義）.
- D. Elkaduwe, G. Klein, K. Elphinstone, *Verified Protection Model of the seL4 Microkernel*, VSTTE 2008.
- T. Sewell, S. Winwood, P. Gammie, T. Murray, J. Andronick, G. Klein, *seL4 Enforces Integrity*, ITP 2011.
- T. Murray et al., *seL4: from General Purpose to a Proof of Information Flow Enforcement*, IEEE S&P 2013.
