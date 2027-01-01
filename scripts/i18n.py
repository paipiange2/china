"""站点多语言文案：界面文案、难度与类型标签、17 个主题与 76 个技能名称（中文 / English / 日本語 / 한국어 / Tiếng Việt）。

资源标题属于第三方作品原名，所有语言均保留英文原文，不在本文件中翻译。
"""
LANGS = ['zh', 'en', 'ja', 'ko', 'vi']
LANG_LABEL = {'zh': '中文', 'en': 'English', 'ja': '日本語', 'ko': '한국어', 'vi': 'Tiếng Việt'}
LANG_HTML = {'zh': 'zh-CN', 'en': 'en', 'ja': 'ja', 'ko': 'ko', 'vi': 'vi'}

# 主题按 README 的领域分组顺序排列：(领域, 主题键列表)
AREAS = [
    {
        'zh': '入门', 'en': 'Getting started', 'ja': '入門', 'ko': '입문', 'vi': 'Nhập môn',
        'topics': ['foundations', 'professions'],
    },
    {
        'zh': '工程', 'en': 'Engineering', 'ja': 'エンジニアリング', 'ko': '엔지니어링', 'vi': 'Kỹ thuật',
        'topics': ['vibecoding', 'agents', 'localai', 'robotics'],
    },
    {
        'zh': '研究', 'en': 'Research', 'ja': '研究', 'ko': '연구', 'vi': 'Nghiên cứu',
        'topics': ['ml', 'evals', 'quant'],
    },
    {
        'zh': '创作', 'en': 'Creative work', 'ja': 'クリエイティブ', 'ko': '창작', 'vi': 'Sáng tạo',
        'topics': ['imagegen', 'filmmaking', 'motion', 'audio', 'spatial', 'gamedev'],
    },
    {
        'zh': '发布与增长', 'en': 'Publishing & growth', 'ja': '発信とグロース', 'ko': '발행과 성장', 'vi': 'Xuất bản & tăng trưởng',
        'topics': ['creators', 'ads'],
    },
]
TOPIC_ORDER = [t for area in AREAS for t in area['topics']]

# 主题键 → (zh, en, ja, ko, vi)
TOPICS = {
    'foundations': ('AI 基础入门', 'AI foundations', 'AI の基礎', 'AI 기초', 'Nhập môn AI'),
    'professions': ('行业应用', 'AI for professions', '職種別 AI 活用', '직업별 AI 활용', 'AI theo ngành nghề'),
    'vibecoding': ('Vibecoding 与开发', 'Vibecoding and development', 'Vibecoding と開発', 'Vibecoding과 개발', 'Vibecoding & phát triển'),
    'agents': ('智能体与自动化', 'Agents and automation', 'エージェントと自動化', '에이전트와 자동화', 'Tác tử & tự động hóa'),
    'localai': ('本地与端侧 AI', 'Local and edge AI', 'ローカル・オンデバイス AI', '로컬·온디바이스 AI', 'AI cục bộ & trên thiết bị'),
    'robotics': ('机器人与智能家居', 'Robotics and smart homes', 'ロボティクスとスマートホーム', '로보틱스와 스마트 홈', 'Robot & nhà thông minh'),
    'ml': ('机器学习与研究', 'Machine learning', '機械学習と研究', '머신러닝과 연구', 'Học máy & nghiên cứu'),
    'evals': ('评估与安全', 'Evaluations and safety', '評価と安全性', '평가와 안전', 'Đánh giá & an toàn'),
    'quant': ('交易与金融', 'Trading and finance', 'トレーディングと金融', '트레이딩과 금융', 'Giao dịch & tài chính'),
    'imagegen': ('图像生成与 ComfyUI', 'Image generation', '画像生成と ComfyUI', '이미지 생성과 ComfyUI', 'Tạo ảnh & ComfyUI'),
    'filmmaking': ('AI 影视制作', 'Filmmaking', 'AI 映像制作', 'AI 영상 제작', 'Làm phim bằng AI'),
    'motion': ('动效设计', 'Motion design', 'モーションデザイン', '모션 디자인', 'Thiết kế chuyển động'),
    'audio': ('音频与语音', 'Audio and voice', 'オーディオと音声', '오디오와 음성', 'Âm thanh & giọng nói'),
    'spatial': ('3D 与空间', '3D and spatial', '3D と空間', '3D와 공간', '3D & không gian'),
    'gamedev': ('游戏开发', 'Game development', 'ゲーム開発', '게임 개발', 'Phát triển game'),
    'creators': ('内容与创作者', 'Content creation', 'コンテンツ制作とクリエイター', '콘텐츠와 크리에이터', 'Nội dung & nhà sáng tạo'),
    'ads': ('广告、增长与电商', 'Advertising and e-commerce', '広告・グロース・EC', '광고·그로스·이커머스', 'Quảng cáo, tăng trưởng & TMĐT'),
}

# 技能文件标识 → (zh, en, ja, ko, vi)
SKILLS = {
    # foundations
    'fd-101': ('AI 基础与免费证书', 'AI Foundations & Free Certificates', 'AI の基礎と無料認定資格', 'AI 기초와 무료 자격증', 'Cơ bản về AI & chứng chỉ miễn phí'),
    'fd-201': ('提示词与上下文设计', 'Prompting & Context Design', 'プロンプトとコンテキスト設計', '프롬프트와 컨텍스트 설계', 'Prompt & thiết kế ngữ cảnh'),
    'fd-301': ('AI 助力学习与语言', 'Learning & Language with AI', 'AI で学ぶ学習と言語習得', 'AI로 배우는 학습과 언어', 'Học tập & ngôn ngữ với AI'),
    'fd-401': ('效率与办公', 'Productivity & Office Work', '業務効率化とオフィス活用', '업무 효율과 오피스 활용', 'Năng suất & công việc văn phòng'),
    'fd-501': ('健康、健身与身心福祉', 'Health, Fitness & Wellbeing', '健康・フィットネス・ウェルビーイング', '건강·피트니스·웰빙', 'Sức khỏe, thể hình & an lạc'),
    # professions
    'pr-101': ('医生与临床医学 AI', 'Doctors & Clinical Medicine AI', '医師と臨床医学の AI', '의사와 임상의학 AI', 'Bác sĩ & AI y học lâm sàng'),
    'pr-201': ('律师、合同与个人事务', 'Lawyers, Contracts & Personal Legal Work', '弁護士・契約・個人の法務', '변호사·계약·개인 법무', 'Luật sư, hợp đồng & việc pháp lý cá nhân'),
    'pr-301': ('HR、招聘与人才运营', 'HR, Recruiting & Talent Operations', 'HR・採用・タレントマネジメント', 'HR·채용·인재 운영', 'HR, tuyển dụng & vận hành nhân tài'),
    'pr-401': ('AI 产品管理', 'AI Product Management', 'AI プロダクトマネジメント', 'AI 프로덕트 매니지먼트', 'Quản lý sản phẩm AI'),
    'pr-501': ('教师与课堂 AI', 'Teachers & Classroom AI', '教師と授業での AI 活用', '교사와 교실 AI', 'Giáo viên & AI trong lớp học'),
    'pr-601': ('译者与本地化管线', 'Translators & Localization Pipelines', '翻訳者とローカライゼーションパイプライン', '번역가와 로컬라이제이션 파이프라인', 'Phiên dịch viên & pipeline bản địa hóa'),
    # vibecoding
    'vc-101': ('Vibecoding 基础与第一个应用', 'Vibecoding Basics & Your First App', 'Vibecoding の基礎と最初のアプリ', 'Vibecoding 기초와 첫 앱', 'Cơ bản Vibecoding & ứng dụng đầu tiên'),
    'vc-201': ('AI 编程助手（Claude Code、Cursor）', 'AI Coding Assistants (Claude Code, Cursor)', 'AI コーディングアシスタント（Claude Code・Cursor）', 'AI 코딩 어시스턴트(Claude Code·Cursor)', 'Trợ lý lập trình AI (Claude Code, Cursor)'),
    'vc-301': ('前端、全栈与 API', 'Frontend, Full-Stack & APIs', 'フロントエンド・フルスタック・API', '프런트엔드·풀스택·API', 'Frontend, full-stack & API'),
    'vc-401': ('DevOps、调试与自动化 QA', 'DevOps, Debugging & Automated QA', 'DevOps・デバッグ・自動 QA', 'DevOps·디버깅·자동화 QA', 'DevOps, gỡ lỗi & QA tự động'),
    'vc-501': ('AI SaaS、创业与独立开发', 'AI SaaS, Startups & Indie Hacking', 'AI SaaS・起業・個人開発', 'AI SaaS·창업·1인 개발', 'AI SaaS, khởi nghiệp & phát triển indie'),
    # agents
    'ag-101': ('智能体基础与工具调用', 'Agent Basics & Tool Calling', 'エージェントの基礎とツール呼び出し', '에이전트 기초와 도구 호출', 'Cơ bản về tác tử & gọi công cụ'),
    'ag-201': ('MCP 服务器与工作流自动化', 'MCP Servers & Workflow Automation', 'MCP サーバーとワークフロー自動化', 'MCP 서버와 워크플로 자동화', 'Máy chủ MCP & tự động hóa quy trình'),
    'ag-301': ('AI 销售与客户支持', 'AI Sales & Customer Support', 'AI 営業とカスタマーサポート', 'AI 영업과 고객 지원', 'AI cho bán hàng & CSKH'),
    'ag-401': ('AI 代理机构与自由职业', 'AI Agencies & Freelancing', 'AI エージェンシーとフリーランス', 'AI 에이전시와 프리랜서', 'Agency AI & làm việc tự do'),
    # localai
    'la-101': ('本地大模型（Ollama、llama.cpp、LM Studio）', 'Local LLMs (Ollama, llama.cpp, LM Studio)', 'ローカル LLM（Ollama・llama.cpp・LM Studio）', '로컬 LLM(Ollama·llama.cpp·LM Studio)', 'LLM cục bộ (Ollama, llama.cpp, LM Studio)'),
    'la-201': ('笔记本上的微调与 LoRA', 'Fine-Tuning & LoRA on a Laptop', 'ノート PC でのファインチューニングと LoRA', '노트북에서 파인튜닝과 LoRA', 'Tinh chỉnh & LoRA trên laptop'),
    'la-301': ('手机与端侧移动 AI', 'Phone & On-Device Mobile AI', 'スマホとモバイル端末の AI', '스마트폰과 모바일 온디바이스 AI', 'AI trên điện thoại & thiết bị di động'),
    # robotics
    'rb-101': ('Home Assistant 与智能家居 AI', 'Home Assistant & Smart Home AI', 'Home Assistant とスマートホーム AI', 'Home Assistant와 스마트 홈 AI', 'Home Assistant & AI nhà thông minh'),
    'rb-201': ('MQTT、Zigbee、Matter 与边缘视觉', 'MQTT, Zigbee, Matter & Edge Vision', 'MQTT・Zigbee・Matter・エッジビジョン', 'MQTT·Zigbee·Matter·엣지 비전', 'MQTT, Zigbee, Matter & thị giác biên'),
    'rb-301': ('机器人感知与仿真', 'Robot Perception & Simulation', 'ロボットの知覚とシミュレーション', '로봇 인지와 시뮬레이션', 'Cảm nhận & mô phỏng robot'),
    'rb-401': ('机器人导航与操作', 'Robot Navigation & Manipulation', 'ロボットのナビゲーションとマニピュレーション', '로봇 내비게이션과 매니퓰레이션', 'Điều hướng & thao tác robot'),
    # ml
    'ml-101': ('数据分析、Excel、SQL 与 BI', 'Data Analysis, Excel, SQL & BI', 'データ分析・Excel・SQL・BI', '데이터 분석·Excel·SQL·BI', 'Phân tích dữ liệu, Excel, SQL & BI'),
    'ml-201': ('机器学习与神经网络基础', 'Machine Learning & Neural Network Basics', '機械学習とニューラルネットワークの基礎', '머신러닝과 신경망 기초', 'Cơ bản về học máy & mạng nơ-ron'),
    'ml-301': ('大模型工程与 Transformer', 'Large Model Engineering & Transformers', '大規模モデル工学と Transformer', '대규모 모델 엔지니어링과 Transformer', 'Kỹ thuật mô hình lớn & Transformer'),
    'ml-401': ('科学智能与数据管线', 'AI for Science & Data Pipelines', '科学 AI とデータパイプライン', '사이언스 AI와 데이터 파이프라인', 'AI khoa học & pipeline dữ liệu'),
    'ml-501': ('AI 研究与前沿论文', 'AI Research & Frontier Papers', 'AI 研究と最新論文', 'AI 연구와 최신 논문', 'Nghiên cứu AI & bài báo mới'),
    # evals
    'ev-101': ('AI 安全、红队测试与失效模式', 'AI Safety, Red Teaming & Failure Modes', 'AI セキュリティ・レッドチーミング・故障モード', 'AI 보안·레드팀·실패 모드', 'An toàn AI, red teaming & chế độ lỗi'),
    'ev-201': ('自动化评估与护栏', 'Automated Evaluations & Guardrails', '自動評価とガードレール', '자동 평가와 가드레일', 'Đánh giá tự động & rào chắn'),
    'ev-301': ('隐私、伦理与 AI 治理', 'Privacy, Ethics & AI Governance', 'プライバシー・倫理・AI ガバナンス', '프라이버시·윤리·AI 거버넌스', 'Quyền riêng tư, đạo đức & quản trị AI'),
    # quant
    'qt-101': ('量化基础与市场数据', 'Quant Basics & Market Data', 'クオンツの基礎と市場データ', '퀀트 기초와 시장 데이터', 'Cơ bản quant & dữ liệu thị trường'),
    'qt-201': ('回测、风控与量化管线', 'Backtesting, Risk & Quant Pipelines', 'バックテスト・リスク管理・クオンツパイプライン', '백테스트·리스크 관리·퀀트 파이프라인', 'Backtest, quản trị rủi ro & pipeline quant'),
    'qt-301': ('会计、记账与发票 OCR', 'Accounting, Bookkeeping & Invoice OCR', '会計・記帳・請求書 OCR', '회계·부기·인보이스 OCR', 'Kế toán, ghi sổ & OCR hóa đơn'),
    'qt-401': ('房地产与地理空间 AI', 'Real Estate & Geospatial AI', '不動産と地理空間 AI', '부동산과 지오스페이셜 AI', 'Bất động sản & AI địa không gian'),
    # imagegen
    'ig-101': ('图像提示词与 Midjourney', 'Image Prompting & Midjourney', '画像プロンプトと Midjourney', '이미지 프롬프트와 Midjourney', 'Prompt hình ảnh & Midjourney'),
    'ig-201': ('Stable Diffusion、Flux 与 LoRA 训练', 'Stable Diffusion, Flux & LoRA Training', 'Stable Diffusion・Flux・LoRA 訓練', 'Stable Diffusion·Flux·LoRA 학습', 'Stable Diffusion, Flux & huấn luyện LoRA'),
    'ig-301': ('ComfyUI 工作流与自定义节点', 'ComfyUI Workflows & Custom Nodes', 'ComfyUI ワークフローとカスタムノード', 'ComfyUI 워크플로와 커스텀 노드', 'Quy trình ComfyUI & node tùy chỉnh'),
    'ig-401': ('时尚、室内与建筑 AI', 'AI for Fashion, Interior & Architecture', 'ファッション・インテリア・建築の AI', '패션·인테리어·건축 AI', 'AI cho thời trang, nội thất & kiến trúc'),
    # filmmaking
    'fm-101': ('故事、剧本与视觉风格开发', 'Story, Script & Visual Style Development', 'ストーリー・脚本・ビジュアル開発', '스토리·시나리오·비주얼 스타일 개발', 'Cốt truyện, kịch bản & phong cách hình ảnh'),
    'fm-201': ('AI 视频模型（Kling、Veo、Sora、Seedance）', 'AI Video Models (Kling, Veo, Sora, Seedance)', 'AI 動画モデル（Kling・Veo・Sora・Seedance）', 'AI 영상 모델(Kling·Veo·Sora·Seedance)', 'Mô hình video AI (Kling, Veo, Sora, Seedance)'),
    'fm-301': ('AI 图片与视频编辑', 'AI Image & Video Editing', 'AI 画像・動画編集', 'AI 이미지·영상 편집', 'Chỉnh sửa ảnh & video bằng AI'),
    'fm-401': ('DaVinci Resolve 与成片输出', 'DaVinci Resolve & Final Output', 'DaVinci Resolve と最終書き出し', 'DaVinci Resolve와 최종 출력', 'DaVinci Resolve & xuất bản thành phẩm'),
    'fm-501': ('开源视频与音频模型', 'Open-Source Video & Audio Models', 'オープンソースの動画・音声モデル', '오픈소스 영상·오디오 모델', 'Mô hình video, âm thanh mã nguồn mở'),
    # motion
    'md-101': ('动效原理与 After Effects', 'Motion Principles & After Effects', 'モーショングラフィックスの原則と After Effects', '모션 원리와 After Effects', 'Nguyên lý chuyển động & After Effects'),
    'md-201': ('CSS、网页与 GSAP 动画', 'CSS, Web & GSAP Animation', 'CSS・Web・GSAP アニメーション', 'CSS·웹·GSAP 애니메이션', 'Hoạt ảnh CSS, web & GSAP'),
    'md-301': ('Remotion 与视频即代码', 'Remotion & Video as Code', 'Remotion とビデオ・アズ・コード', 'Remotion과 비디오 애즈 코드', 'Remotion & video như mã nguồn'),
    'md-401': ('AI 动态图形与交互式 Rive', 'AI Motion Graphics & Interactive Rive', 'AI モーショングラフィックスとインタラクティブ Rive', 'AI 모션 그래픽과 인터랙티브 Rive', 'Đồ họa chuyển động AI & Rive tương tác'),
    # audio
    'au-101': ('AI 音乐创作（Suno 与 Udio）', 'AI Music Creation (Suno & Udio)', 'AI 音楽制作（Suno と Udio）', 'AI 음악 제작(Suno·Udio)', 'Sáng tác nhạc bằng AI (Suno & Udio)'),
    'au-201': ('混音、母带与发行', 'Mixing, Mastering & Distribution', 'ミックス・マスタリング・配信', '믹싱·마스터링·배포', 'Mix, master & phát hành'),
    'au-301': ('配音与文本转语音（ElevenLabs）', 'Voiceover & Text-to-Speech (ElevenLabs)', 'ナレーションと音声合成（ElevenLabs）', '내레이션과 음성 합성(ElevenLabs)', 'Lồng tiếng & chuyển văn bản thành giọng nói (ElevenLabs)'),
    'au-401': ('配音译制、口型同步与数字人', 'Dubbing, Lip Sync & Digital Humans', '吹き替え・リップシンク・デジタルヒューマン', '더빙·립싱크·디지털 휴먼', 'Lồng tiếng chuyển ngữ, khớp khẩu hình & người kỹ thuật số'),
    'au-501': ('AI 播客与音频内容', 'AI Podcasts & Audio Content', 'AI ポッドキャストと音声コンテンツ', 'AI 팟캐스트와 오디오 콘텐츠', 'Podcast & nội dung âm thanh bằng AI'),
    # spatial
    'sp-101': ('Blender 基础与 3D 建模', 'Blender Basics & 3D Modeling', 'Blender の基礎と 3D モデリング', 'Blender 기초와 3D 모델링', 'Cơ bản Blender & mô hình hóa 3D'),
    'sp-201': ('材质、灯光与渲染', 'Materials, Lighting & Rendering', 'マテリアル・ライティング・レンダリング', '머티리얼·라이팅·렌더링', 'Vật liệu, ánh sáng & render'),
    'sp-301': ('高斯泼溅与摄影测量', 'Gaussian Splatting & Photogrammetry', '3D ガウシアンスプラッティングとフォトグラメトリ', '3D 가우시안 스플래팅과 포토그래메트리', 'Gaussian Splatting & photogrammetry'),
    'sp-401': ('交互式 3D 与 WebGL（Three.js）', 'Interactive 3D & WebGL (Three.js)', 'インタラクティブ 3D と WebGL（Three.js）', '인터랙티브 3D와 WebGL(Three.js)', '3D tương tác & WebGL (Three.js)'),
    'sp-501': ('Blender Python 脚本与管线', 'Blender Python Scripting & Pipelines', 'Blender の Python スクリプトとパイプライン', 'Blender Python 스크립트와 파이프라인', 'Script Python & pipeline trong Blender'),
    # gamedev
    'gd-101': ('AI 游戏美术、精灵图与 3D 资产', 'AI Game Art, Sprites & 3D Assets', 'AI ゲームアート・スプライト・3D アセット', 'AI 게임 아트·스프라이트·3D 에셋', 'Mỹ thuật game, sprite & tài sản 3D bằng AI'),
    'gd-201': ('AI 游戏编程与玩法机制', 'AI Game Programming & Gameplay Mechanics', 'AI ゲームプログラミングとゲームメカニクス', 'AI 게임 프로그래밍과 게임 메커니즘', 'Lập trình game & cơ chế gameplay bằng AI'),
    'gd-301': ('Godot、网页与 Roblox 游戏', 'Godot, Web & Roblox Games', 'Godot・Web・Roblox ゲーム開発', 'Godot·웹·Roblox 게임 개발', 'Game Godot, web & Roblox'),
    'gd-401': ('用 AI 开发 Unity 与 Unreal Engine', 'Building Unity & Unreal Engine Games with AI', 'AI で作る Unity・Unreal Engine', 'AI로 만드는 Unity·Unreal Engine', 'Làm game Unity & Unreal Engine với AI'),
    'gd-501': ('游戏发行与营销', 'Game Publishing & Marketing', 'ゲームのリリースとマーケティング', '게임 출시와 마케팅', 'Phát hành & marketing game'),
    # creators
    'cr-101': ('频道策略、钩子与缩略图', 'Channel Strategy, Hooks & Thumbnails', 'チャンネル戦略・フック・サムネイル', '채널 전략·후킹·썸네일', 'Chiến lược kênh, hook & hình thu nhỏ'),
    'cr-201': ('无脸 YouTube 与自动化', 'Faceless YouTube & Automation', '顔出しなし YouTube と自動化', '얼굴 없는 YouTube와 자동화', 'YouTube không lộ mặt & tự động hóa'),
    'cr-301': ('短视频：Shorts、Reels 与 TikTok', 'Short-Form Video: Shorts, Reels & TikTok', 'ショート動画：Shorts・Reels・TikTok', '숏폼: Shorts·Reels·TikTok', 'Video ngắn: Shorts, Reels & TikTok'),
    'cr-401': ('AI 网红与虚拟形象', 'AI Influencers & Virtual Avatars', 'AI インフルエンサーとバーチャルアバター', 'AI 인플루언서와 버추얼 아바타', 'Influencer AI & avatar ảo'),
    'cr-501': ('写作、文案与 Newsletter', 'Writing, Copywriting & Newsletters', 'ライティング・コピー・ニュースレター', '글쓰기·카피라이팅·뉴스레터', 'Viết lách, copywriting & bản tin'),
    'cr-601': ('图书、KDP 与 AI 漫画', 'Books, KDP & AI Comics', '書籍・KDP・AI コミック', '도서·KDP·AI 만화', 'Sách, KDP & truyện tranh AI'),
    # ads
    'ad-101': ('效果广告与 AI UGC 创意', 'Performance Ads & AI UGC Creatives', '効果広告と AI UGC クリエイティブ', '효과 광고와 AI UGC 크리에이티브', 'Quảng cáo hiệu suất & sáng tạo UGC bằng AI'),
    'ad-201': ('AI 营销、SEO 与内容增长', 'AI Marketing, SEO & Content Growth', 'AI マーケティング・SEO・コンテンツグロース', 'AI 마케팅·SEO·콘텐츠 성장', 'AI marketing, SEO & tăng trưởng nội dung'),
    'ad-301': ('AI 电商与 Shopify 自动化', 'AI E-commerce & Shopify Automation', 'AI EC と Shopify 自動化', 'AI 이커머스와 Shopify 자동화', 'TMĐT bằng AI & tự động hóa Shopify'),
}

LIDX = {lang: i for i, lang in enumerate(LANGS)}

REPO = 'https://github.com/paipiange2/china'
UPSTREAM = 'https://github.com/unicodef1wn/aiskilltree'

_FOOT_LINKS = (
    f'<a href="{UPSTREAM}" target="_blank" rel="noopener">unicodef1wn/aiskilltree</a>',
    f'<a href="{REPO}/blob/main/LICENSE" target="_blank" rel="noopener">MIT + NO CLAUDE</a>',
    f'<a href="{REPO}" target="_blank" rel="noopener">',
)

TEXTS = {
    'zh': {
        'brand_tag': '中文版',
        'nav': {'home': '首页', 'start': '从这里开始', 'topics': '全部主题', 'glossary': '中英对照表', 'contribute': '参与贡献'},
        'theme_dark': '深色模式', 'theme_light': '浅色模式',
        'filter_placeholder': '筛选资源：输入工具名、作者或关键词，例如 python / 视频 / freeCodeCamp',
        'filter_total': '共 {n} 条', 'filter_match': '匹配 {shown} / {total} 条', 'to_top': '返回顶部',
        'levels': ['入门', '进阶', '高级', '专家', '未分级'],
        'types': {'Article': '文章', 'Course': '课程', 'Docs': '文档', 'Paper': '论文', 'Repo': '仓库', 'Tool': '工具', 'Video': '视频', 'X': '推文'},
        'by': '作者：',
        'footer': (
            f'中文汉化版 · 内容来自上游开源项目 {_FOOT_LINKS[0]}，遵循 {_FOOT_LINKS[1]} 许可。<br>'
            f'资源标题保留英文原文以便检索与溯源 · 本页由 <code>scripts/build_site.py</code> 从数据自动生成 · {_FOOT_LINKS[2]}GitHub 仓库</a>'
        ),
        'topic': {'lead': '先选择一个技能，再选择难度等级。', 'count': '{n} 个资源', 'all_topics': '全部主题', 'start': '从这里开始', 'contribute': '参与贡献'},
        'skill': {
            'pick': '选择难度', 'note': '点击标题即可打开。未分级表示难度尚未确定。可用 Ctrl+F 或 ⌘F 搜索，也可在上方筛选框输入关键词。',
            'switch': '切换难度', 'other': '其他技能', 'back': '返回难度选择', 'empty': '暂无资源。',
            'all_topics': '全部主题', 'topic_index': '本主题技能', 'contribute': '推荐资源',
        },
        'home': {
            'tagline': '免费的 AI 学习路线图。按技能与难度浏览教程、课程、论文和 GitHub 项目。',
            'notice': 'AI Skill Tree 的多语言站点（中文汉化为本仓库主版本）：可在右上角切换 English / 日本語 / 한국어 / Tiếng Việt。',
            'stats': '{topics} 个主题 · {skills} 个技能 · {resources} 个资源',
            'start_lead': '所有内容都可以直接在浏览器中阅读，无需下载、注册账号或编程经验。部分外部站点可能需要付费或登录。',
            'steps': [
                '打开<a href="browse/foundations/fd-101.html#level-1">零基础 AI 入门</a>。挑一个视频或一篇文章，点击标题即可跳转。',
                '试着<a href="browse/foundations/fd-201.html#level-1">写一条提示词</a>。给 AI 助手一段短文，让它提炼三点摘要，再和原文对比：它漏掉了什么？',
                '从下方挑一个项目开始。有「入门」等级时优先选择；「未分级」表示难度尚未评估。',
            ],
            'search_tip': '想找特定内容？打开任意技能页面，按 <strong>Ctrl+F</strong> 或 <strong>⌘F</strong> 搜索，或使用页面顶部的筛选框按关键词过滤。',
            'start_head': '从这里开始', 'projects_head': '选择一个项目',
            'projects_table': ['我想……', '先从这里开始', '接着试试'],
            'projects': [('做出我的第一个网页应用', 'vc-101', 'vc-301'), ('把重复性工作自动化', 'ag-101', 'ag-201'), ('在自己的电脑上运行模型', 'la-101', 'la-201'), ('策划一部短片', 'fm-101', 'ig-101')],
            'labels_note': '资源标题保留英文原文以便检索与溯源；难度等级与资源类型标签已本地化。',
            'topics_head': '浏览主题', 'topics_table': ['领域', '主题合集'],
            'areas': [{'name': '入门', 'topics': ['foundations', 'professions']}, {'name': '工程', 'topics': ['vibecoding', 'agents', 'localai', 'robotics']},
                      {'name': '研究', 'topics': ['ml', 'evals', 'quant']}, {'name': '创作', 'topics': ['imagegen', 'filmmaking', 'motion', 'audio', 'spatial', 'gamedev']},
                      {'name': '发布与增长', 'topics': ['creators', 'ads']}],
            'contribute_head': '参与补齐内容',
            'contribute_html': '试过未分级的链接？告诉我们开始前想了解什么，或直接<a href="{root}CONTRIBUTING.html">建议一个难度等级</a>。完整流程见<a href="{root}CONTRIBUTING.html">贡献指南</a>，也可以<a href="{repo}/issues/new/choose" target="_blank" rel="noopener">提交 Issue</a>。',
            'about_head': '关于本仓库',
            'about_html': '目录源文件是 <a href="{repo}/tree/main/resources" target="_blank" rel="noopener">resources/</a> 下的 JSON，页面由脚本生成，因此手工改页面会被覆盖。外部链接指向原始发布者，版权归其所有。汉化与站点改动沿用 MIT + NO CLAUDE 许可，细节见 <a href="{root}REFERENCE.html">REFERENCE.md</a>。全部 53,584 条资源标题另见<a href="{root}translations/index.html">中英对照表</a>。',
        },
    },
    'en': {
        'brand_tag': 'English',
        'nav': {'home': 'Home', 'start': 'Start here', 'topics': 'Topics', 'glossary': 'ZH–EN glossary', 'contribute': 'Contribute'},
        'theme_dark': 'Dark', 'theme_light': 'Light',
        'filter_placeholder': 'Filter resources: tool, author or keyword, e.g. python / video / freeCodeCamp',
        'filter_total': '{n} items', 'filter_match': '{shown} of {total}', 'to_top': 'Back to top',
        'levels': ['Beginner', 'Intermediate', 'Advanced', 'Expert', 'Unrated'],
        'types': {'Article': 'Article', 'Course': 'Course', 'Docs': 'Docs', 'Paper': 'Paper', 'Repo': 'Repo', 'Tool': 'Tool', 'Video': 'Video', 'X': 'X post'},
        'by': 'By ',
        'footer': (
            f'Multilingual edition · Content from the open-source project {_FOOT_LINKS[0]}, licensed under {_FOOT_LINKS[1]}.<br>'
            f'Resource titles stay in their original English for search and attribution · Page generated from data by <code>scripts/build_site.py</code> · {_FOOT_LINKS[2]}GitHub repository</a>'
        ),
        'topic': {'lead': 'Pick a skill first, then choose a difficulty level.', 'count': '{n} resources', 'all_topics': 'All topics', 'start': 'Start here', 'contribute': 'Contribute'},
        'skill': {
            'pick': 'Choose a level', 'note': 'Click a title to open it. Unrated means no difficulty has been assigned yet. Use Ctrl+F or ⌘F, or filter with the box above.',
            'switch': 'Switch level', 'other': 'Other skills', 'back': 'Back to levels', 'empty': 'No resources yet.',
            'all_topics': 'All topics', 'topic_index': 'Skills in this topic', 'contribute': 'Suggest a resource',
        },
        'home': {
            'tagline': 'A free learning roadmap for AI — browse tutorials, courses, papers and GitHub projects by skill and difficulty.',
            'notice': 'This is the multilingual site of AI Skill Tree. Chinese is the original language of this repository; switch editions with the language menu in the top bar.',
            'doc_link': 'English README',
            'stats': '{topics} topics · {skills} skills · {resources} resources',
            'start_lead': 'Everything is readable in the browser. No download, account or coding experience needed. Some external sites may charge or ask you to sign in.',
            'steps': [
                'Open <a href="browse/foundations/fd-101.html#level-1">AI foundations &amp; free certificates</a>. Pick one video or article and click its title.',
                'Try <a href="browse/foundations/fd-201.html#level-1">writing a prompt</a>. Give an assistant a short paragraph, ask for a three-point summary and compare it with the original.',
                'Choose a project below. Start at <em>Beginner</em> where available; <em>Unrated</em> means nobody has assigned a difficulty yet.',
            ],
            'search_tip': 'Looking for something specific? Open a skill page and press <strong>Ctrl+F</strong> or <strong>⌘F</strong>, or type into the filter box at the top.',
            'start_head': 'Start here', 'projects_head': 'Pick a project',
            'projects_table': ['I want to…', 'Start here', 'Try this next'],
            'projects': [('Build my first web app', 'vc-101', 'vc-301'), ('Automate a repetitive task', 'ag-101', 'ag-201'), ('Run a model on my laptop', 'la-101', 'la-201'), ('Plan a short film', 'fm-101', 'ig-101')],
            'labels_note': 'Resource titles stay in their original English so they remain searchable and attributable; difficulty levels and type labels are localized.',
            'topics_head': 'Browse topics', 'topics_table': ['Area', 'Collections'],
            'areas': [{'name': 'Getting started', 'topics': ['foundations', 'professions']}, {'name': 'Engineering', 'topics': ['vibecoding', 'agents', 'localai', 'robotics']},
                      {'name': 'Research', 'topics': ['ml', 'evals', 'quant']}, {'name': 'Creative work', 'topics': ['imagegen', 'filmmaking', 'motion', 'audio', 'spatial', 'gamedev']},
                      {'name': 'Publishing & growth', 'topics': ['creators', 'ads']}],
            'contribute_head': 'Help fill a gap',
            'contribute_html': 'Tried an unrated link? Tell us what you needed to know before starting, or <a href="{root}CONTRIBUTING.en.html">suggest a difficulty level</a>. The <a href="{root}CONTRIBUTING.en.html">contribution guide</a> explains the workflow, or you can <a href="{repo}/issues/new/choose" target="_blank" rel="noopener">open an issue</a>.',
            'about_head': 'About this repository',
            'about_html': 'The catalog lives in JSON files under <a href="{repo}/tree/main/resources" target="_blank" rel="noopener">resources/</a>; pages are generated from it, so hand edits will be overwritten. External links point to the original publishers, who retain rights to their work. Localization and site changes are released under MIT + NO CLAUDE; see <a href="{root}REFERENCE.html">REFERENCE.md</a>. All 53,584 titles are also listed in the <a href="{root}translations/index.html">Chinese–English glossary</a> (Chinese page).',
        },
    },
    'ja': {
        'brand_tag': '日本語',
        'nav': {'home': 'ホーム', 'start': 'はじめに', 'topics': 'トピック', 'glossary': '中英対訳表', 'contribute': 'コントリビュート'},
        'theme_dark': 'ダーク', 'theme_light': 'ライト',
        'filter_placeholder': 'リソースを絞り込む：ツール名・著者・キーワード（例：python / 動画 / freeCodeCamp）',
        'filter_total': '全 {n} 件', 'filter_match': '{shown} / {total} 件', 'to_top': 'ページ上部へ',
        'levels': ['入門', '中級', '上級', 'エキスパート', '未分類'],
        'types': {'Article': '記事', 'Course': 'コース', 'Docs': 'ドキュメント', 'Paper': '論文', 'Repo': 'リポジトリ', 'Tool': 'ツール', 'Video': '動画', 'X': 'X ポスト'},
        'by': '著者：',
        'footer': (
            f'多言語版 · コンテンツはオープンソースプロジェクト {_FOOT_LINKS[0]} に由来し、{_FOOT_LINKS[1]} ライセンスで提供されます。<br>'
            f'リソースタイトルは検索と出典のため英語原文のまま · このページは <code>scripts/build_site.py</code> がデータから自動生成 · {_FOOT_LINKS[2]}GitHub リポジトリ</a>'
        ),
        'topic': {'lead': 'まずスキルを選び、次に難易度を選びます。', 'count': '{n} リソース', 'all_topics': 'すべてのトピック', 'start': 'はじめに', 'contribute': 'コントリビュート'},
        'skill': {
            'pick': '難易度を選ぶ', 'note': 'タイトルをクリックすると開きます。未分類は難易度が未設定という意味です。Ctrl+F / ⌘F または上部の絞り込みボックスで検索できます。',
            'switch': '難易度を切り替え', 'other': '他のスキル', 'back': '難易度選択に戻る', 'empty': 'リソースはまだありません。',
            'all_topics': 'すべてのトピック', 'topic_index': 'このトピックのスキル', 'contribute': 'リソースを推薦',
        },
        'home': {
            'tagline': 'AI を無料で学べるロードマップ。スキルと難易度別に、チュートリアル・コース・論文・GitHub プロジェクトを探せます。',
            'notice': 'AI Skill Tree の多言語サイトです。このリポジトリの主言語は中国語で、右上の言語メニューから各言語版に切り替えられます。',
            'doc_link': '日本語 README',
            'stats': '{topics} トピック · {skills} スキル · {resources} リソース',
            'start_lead': 'すべてブラウザで読めます。ダウンロードもアカウントもプログラミング経験も不要です。外部サイトは有料またはログインが必要な場合があります。',
            'steps': [
                '<a href="browse/foundations/fd-101.html#level-1">AI の基礎と無料認定資格</a>を開き、動画か記事を 1 つ選んでタイトルをクリックします。',
                '<a href="browse/foundations/fd-201.html#level-1">プロンプトを書く</a>を試します。短い文章を渡して 3 点要約を頼み、原文と比べてみましょう。',
                '下のプロジェクトから選びます。可能なら「入門」から。 「未分類」は難易度が未設定という意味です。',
            ],
            'search_tip': '探しているものがあるときは、スキルページを開いて <strong>Ctrl+F</strong> / <strong>⌘F</strong> で検索するか、ページ上部の絞り込みボックスを使ってください。',
            'start_head': 'はじめに', 'projects_head': 'プロジェクトを選ぶ',
            'projects_table': ['やりたいこと', 'まずここから', '次にこれ'],
            'projects': [('最初の Web アプリを作る', 'vc-101', 'vc-301'), ('繰り返し作業を自動化する', 'ag-101', 'ag-201'), ('手元の PC でモデルを動かす', 'la-101', 'la-201'), ('短編映像を企画する', 'fm-101', 'ig-101')],
            'labels_note': 'リソースのタイトルは検索と出典のため英語原文のままです。難易度と種別ラベルは日本語化しています。',
            'topics_head': 'トピックを見る', 'topics_table': ['分野', 'トピック'],
            'areas': [{'name': '入門', 'topics': ['foundations', 'professions']}, {'name': 'エンジニアリング', 'topics': ['vibecoding', 'agents', 'localai', 'robotics']},
                      {'name': '研究', 'topics': ['ml', 'evals', 'quant']}, {'name': 'クリエイティブ', 'topics': ['imagegen', 'filmmaking', 'motion', 'audio', 'spatial', 'gamedev']},
                      {'name': '発信とグロース', 'topics': ['creators', 'ads']}],
            'contribute_head': '不足を埋める',
            'contribute_html': '未分類のリンクを試したら、始める前に知りたかったことを教えてください。<a href="{root}CONTRIBUTING.ja.html">コントリビューションガイド</a>に手順があり、<a href="{repo}/issues/new/choose" target="_blank" rel="noopener">Issue の作成</a>もできます。',
            'about_head': 'このリポジトリについて',
            'about_html': 'カタログの原本は <a href="{repo}/tree/main/resources" target="_blank" rel="noopener">resources/</a> の JSON で、ページはそこから生成されます。外部リンクは原著者に帰属し、権利は各著者にあります。ローカライズとサイトの変更は MIT + NO CLAUDE で公開されています（<a href="{root}REFERENCE.html">REFERENCE.md</a>）。全 53,584 タイトルの<a href="{root}translations/index.html">中英対訳表</a>（中国語ページ）もあります。',
        },
    },
    'ko': {
        'brand_tag': '한국어',
        'nav': {'home': '홈', 'start': '시작하기', 'topics': '주제', 'glossary': '중영 대조표', 'contribute': '기여하기'},
        'theme_dark': '다크', 'theme_light': '라이트',
        'filter_placeholder': '리소스 필터: 도구명·작성자·키워드 (예: python / 영상 / freeCodeCamp)',
        'filter_total': '총 {n}개', 'filter_match': '{shown} / {total}개', 'to_top': '맨 위로',
        'levels': ['입문', '중급', '고급', '전문가', '미분류'],
        'types': {'Article': '아티클', 'Course': '강좌', 'Docs': '문서', 'Paper': '논문', 'Repo': '저장소', 'Tool': '도구', 'Video': '영상', 'X': 'X 게시물'},
        'by': '작성자: ',
        'footer': (
            f'다국어 버전 · 콘텐츠는 오픈소스 프로젝트 {_FOOT_LINKS[0]}에서 제공되며 {_FOOT_LINKS[1]} 라이선스를 따릅니다.<br>'
            f'리소스 제목은 검색과 출처 표기를 위해 영어 원문 유지 · 이 페이지는 <code>scripts/build_site.py</code>가 데이터에서 자동 생성 · {_FOOT_LINKS[2]}GitHub 저장소</a>'
        ),
        'topic': {'lead': '먼저 스킬을 고르고, 이어서 난이도를 선택하세요.', 'count': '{n}개 리소스', 'all_topics': '모든 주제', 'start': '시작하기', 'contribute': '기여하기'},
        'skill': {
            'pick': '난이도 선택', 'note': '제목을 클릭하면 열립니다. 미분류는 난이도가 아직 정해지지 않았다는 뜻입니다. Ctrl+F / ⌘F 또는 위쪽 필터 상자로 검색하세요.',
            'switch': '난이도 전환', 'other': '다른 스킬', 'back': '난이도 선택으로 돌아가기', 'empty': '아직 리소스가 없습니다.',
            'all_topics': '모든 주제', 'topic_index': '이 주제의 스킬', 'contribute': '리소스 제안',
        },
        'home': {
            'tagline': '무료 AI 학습 로드맵 — 스킬과 난이도별로 튜토리얼, 강좌, 논문, GitHub 프로젝트를 찾아보세요.',
            'notice': 'AI Skill Tree의 다국어 사이트입니다. 이 저장소의 주 언어는 중국어이며, 상단 언어 메뉴에서 다른 언어판으로 바꿀 수 있습니다.',
            'doc_link': '한국어 README',
            'stats': '{topics}개 주제 · {skills}개 스킬 · {resources}개 리소스',
            'start_lead': '모든 내용은 브라우저에서 바로 읽을 수 있습니다. 다운로드, 계정, 코딩 경험이 필요 없습니다. 일부 외부 사이트는 유료이거나 로그인이 필요할 수 있습니다.',
            'steps': [
                '<a href="browse/foundations/fd-101.html#level-1">AI 기초와 무료 자격증</a>을 엽니다. 영상이나 글 하나를 골라 제목을 클릭하세요.',
                '<a href="browse/foundations/fd-201.html#level-1">프롬프트 쓰기</a>를 시도해 봅니다. 짧은 글을 주고 세 줄 요약을 요청한 뒤 원문과 비교해 보세요.',
                '아래 프로젝트 중 하나를 고릅니다. 가능하면 「입문」부터 시작하고, 「미분류」는 난이도가 아직 정해지지 않았다는 뜻입니다.',
            ],
            'search_tip': '특정 내용을 찾는다면 스킬 페이지를 열고 <strong>Ctrl+F</strong> 또는 <strong>⌘F</strong>로 검색하거나, 페이지 상단의 필터 상자를 사용하세요.',
            'start_head': '시작하기', 'projects_head': '프로젝트 고르기',
            'projects_table': ['하고 싶은 것', '여기서 시작', '다음 단계'],
            'projects': [('첫 웹 앱 만들기', 'vc-101', 'vc-301'), ('반복 작업 자동화', 'ag-101', 'ag-201'), ('노트북에서 모델 실행', 'la-101', 'la-201'), ('단편 영상 기획', 'fm-101', 'ig-101')],
            'labels_note': '리소스 제목은 검색과 출처 표기를 위해 영어 원문을 유지합니다. 난이도와 유형 라벨은 한국어로 번역했습니다.',
            'topics_head': '주제 둘러보기', 'topics_table': ['분야', '주제'],
            'areas': [{'name': '입문', 'topics': ['foundations', 'professions']}, {'name': '엔지니어링', 'topics': ['vibecoding', 'agents', 'localai', 'robotics']},
                      {'name': '연구', 'topics': ['ml', 'evals', 'quant']}, {'name': '창작', 'topics': ['imagegen', 'filmmaking', 'motion', 'audio', 'spatial', 'gamedev']},
                      {'name': '발행과 성장', 'topics': ['creators', 'ads']}],
            'contribute_head': '빈틈 채우기',
            'contribute_html': '미분류 링크를 써 봤다면 시작 전에 알고 싶었던 점을 알려 주세요. <a href="{root}CONTRIBUTING.ko.html">기여 가이드</a>에 절차가 있고, <a href="{repo}/issues/new/choose" target="_blank" rel="noopener">이슈 작성</a>도 가능합니다.',
            'about_head': '저장소 안내',
            'about_html': '카탈로그 원본은 <a href="{repo}/tree/main/resources" target="_blank" rel="noopener">resources/</a>의 JSON이며 페이지는 여기서 생성되므로 직접 수정하면 덮어써집니다. 외부 링크의 권리는 각 원저자에게 있습니다. 번역과 사이트 변경은 MIT + NO CLAUDE로 배포됩니다(<a href="{root}REFERENCE.html">REFERENCE.md</a>). 53,584개 제목의 <a href="{root}translations/index.html">중영 대조표</a>(중국어 페이지)도 제공합니다.',
        },
    },
    'vi': {
        'brand_tag': 'Tiếng Việt',
        'nav': {'home': 'Trang chủ', 'start': 'Bắt đầu', 'topics': 'Chủ đề', 'glossary': 'Đối chiếu Trung–Anh', 'contribute': 'Đóng góp'},
        'theme_dark': 'Tối', 'theme_light': 'Sáng',
        'filter_placeholder': 'Lọc tài nguyên: tên công cụ, tác giả hoặc từ khóa (vd. python / video / freeCodeCamp)',
        'filter_total': 'Tổng {n} mục', 'filter_match': '{shown} / {total} mục', 'to_top': 'Lên đầu trang',
        'levels': ['Nhập môn', 'Trung cấp', 'Nâng cao', 'Chuyên gia', 'Chưa phân loại'],
        'types': {'Article': 'Bài viết', 'Course': 'Khóa học', 'Docs': 'Tài liệu', 'Paper': 'Bài báo', 'Repo': 'Kho mã', 'Tool': 'Công cụ', 'Video': 'Video', 'X': 'Bài đăng X'},
        'by': 'Tác giả: ',
        'footer': (
            f'Bản đa ngôn ngữ · Nội dung từ dự án mã nguồn mở {_FOOT_LINKS[0]}, giấy phép {_FOOT_LINKS[1]}.<br>'
            f'Tiêu đề tài nguyên giữ nguyên tiếng Anh để tra cứu và ghi nguồn · Trang được tạo tự động từ dữ liệu bởi <code>scripts/build_site.py</code> · {_FOOT_LINKS[2]}Kho GitHub</a>'
        ),
        'topic': {'lead': 'Chọn một kỹ năng trước, sau đó chọn độ khó.', 'count': '{n} tài nguyên', 'all_topics': 'Tất cả chủ đề', 'start': 'Bắt đầu', 'contribute': 'Đóng góp'},
        'skill': {
            'pick': 'Chọn độ khó', 'note': 'Bấm vào tiêu đề để mở. Chưa phân loại nghĩa là chưa xếp độ khó. Dùng Ctrl+F / ⌘F hoặc ô lọc phía trên để tìm.',
            'switch': 'Đổi độ khó', 'other': 'Kỹ năng khác', 'back': 'Quay lại chọn độ khó', 'empty': 'Chưa có tài nguyên.',
            'all_topics': 'Tất cả chủ đề', 'topic_index': 'Kỹ năng trong chủ đề', 'contribute': 'Đề xuất tài nguyên',
        },
        'home': {
            'tagline': 'Lộ trình học AI miễn phí — duyệt hướng dẫn, khóa học, bài báo và dự án GitHub theo kỹ năng và độ khó.',
            'notice': 'Đây là website đa ngôn ngữ của AI Skill Tree. Ngôn ngữ gốc của kho này là tiếng Trung; đổi bản ngôn ngữ ở menu phía trên.',
            'doc_link': 'README tiếng Việt',
            'stats': '{topics} chủ đề · {skills} kỹ năng · {resources} tài nguyên',
            'start_lead': 'Mọi nội dung đều đọc trực tiếp trên trình duyệt, không cần tải về, tài khoản hay kinh nghiệm lập trình. Một số trang ngoài có thể thu phí hoặc yêu cầu đăng nhập.',
            'steps': [
                'Mở <a href="browse/foundations/fd-101.html#level-1">Cơ bản về AI &amp; chứng chỉ miễn phí</a>. Chọn một video hoặc bài viết và bấm vào tiêu đề.',
                'Thử <a href="browse/foundations/fd-201.html#level-1">viết prompt</a>: đưa cho trợ lý một đoạn ngắn, yêu cầu tóm tắt ba ý rồi so với bản gốc.',
                'Chọn một dự án bên dưới. Ưu tiên mức 「Nhập môn」 nếu có; 「Chưa phân loại」 nghĩa là chưa xếp độ khó.',
            ],
            'search_tip': 'Cần tìm nội dung cụ thể? Mở trang kỹ năng và nhấn <strong>Ctrl+F</strong> hoặc <strong>⌘F</strong>, hoặc gõ vào ô lọc ở đầu trang.',
            'start_head': 'Bắt đầu từ đây', 'projects_head': 'Chọn một dự án',
            'projects_table': ['Tôi muốn…', 'Bắt đầu tại', 'Tiếp theo'],
            'projects': [('Làm ứng dụng web đầu tiên', 'vc-101', 'vc-301'), ('Tự động hóa việc lặp lại', 'ag-101', 'ag-201'), ('Chạy mô hình trên laptop', 'la-101', 'la-201'), ('Lên ý tưởng phim ngắn', 'fm-101', 'ig-101')],
            'labels_note': 'Tiêu đề tài nguyên giữ nguyên tiếng Anh để tra cứu và ghi nguồn; nhãn độ khó và loại tài nguyên đã được bản địa hóa.',
            'topics_head': 'Duyệt chủ đề', 'topics_table': ['Lĩnh vực', 'Bộ sưu tập'],
            'areas': [{'name': 'Nhập môn', 'topics': ['foundations', 'professions']}, {'name': 'Kỹ thuật', 'topics': ['vibecoding', 'agents', 'localai', 'robotics']},
                      {'name': 'Nghiên cứu', 'topics': ['ml', 'evals', 'quant']}, {'name': 'Sáng tạo', 'topics': ['imagegen', 'filmmaking', 'motion', 'audio', 'spatial', 'gamedev']},
                      {'name': 'Xuất bản & tăng trưởng', 'topics': ['creators', 'ads']}],
            'contribute_head': 'Cùng lấp khoảng trống',
            'contribute_html': 'Đã thử một liên kết chưa phân loại? Hãy cho biết bạn cần biết gì trước khi bắt đầu. Quy trình nằm trong <a href="{root}CONTRIBUTING.vi.html">hướng dẫn đóng góp</a>, hoặc <a href="{repo}/issues/new/choose" target="_blank" rel="noopener">tạo issue</a>.',
            'about_head': 'Về kho này',
            'about_html': 'Danh mục gốc là các tệp JSON trong <a href="{repo}/tree/main/resources" target="_blank" rel="noopener">resources/</a>; trang được sinh từ đó nên sửa tay sẽ bị ghi đè. Liên kết ngoài thuộc về nhà xuất bản gốc, bản quyền thuộc tác giả. Phần bản địa hóa và website phát hành theo MIT + NO CLAUDE; chi tiết ở <a href="{root}REFERENCE.html">REFERENCE.md</a>. Toàn bộ 53,584 tiêu đề có trong <a href="{root}translations/index.html">bảng đối chiếu Trung–Anh</a> (trang tiếng Trung).',
        },
    },
}
