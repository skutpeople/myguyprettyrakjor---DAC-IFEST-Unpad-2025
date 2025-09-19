POSITION_CATERGORY = {
    "fullstack": ["fullstack", "full-stack", "full stack"],
    "frontend": ["frontend", "front end", "front-end", "web developer", "web engineer", "react", "vue", "angular", "nextjs"],
    "backend": ["backend", "back end", "back-end", "php", "java developer", "golang", "rust", "springboot", "dotnet", ".net", "api developer"],
    "mobile": ["mobile", "android", "ios", "flutter", "react native", "kotlin", "swift"],
    "tester": ["qa", "quality assurance", "test engineer", "sqa", "software tester", "manual testing", "automation testing"],
    "student": ["mahasiswa", "student", "siswa", "fresh graduate", "internship", "magang", "final year"],
    "designer": ["ui", "ux", "designer", "graphic", "visual", "content creator", "illustrator"],
    "pm": ["project manager", "scrum master", "product manager"],
    "analyst": ["system analyst", "business analyst", "data analyst"],
    "writer": ["technical writer", "document engineer"],
    "support": ["it support", "helpdesk", "noc", "system implementor", "sysadmin"],
    "otherdev": ["engineer", "developer", "programmer", "software engineer", "application developer", "it"]
}

TECH_STACK_MAPPING = {
    "python": "language_python","java": "language_java","php": "language_php","javascript": "language_javascript",
    "typescript": "language_typescript","golang": "language_golang","go": "language_golang","c": "language_c",
    "c++": "language_cpp","c#": "language_csharp","kotlin": "language_kotlin","swift": "language_swift",
    "dart": "language_dart","ruby": "language_ruby","rust": "language_rust","r": "language_r","scala": "language_scala",
    "elixir": "language_elixir","haskell": "language_haskell",
    "react": "frontend_react","reactjs": "frontend_react","vue": "frontend_vue","vuejs": "frontend_vue",
    "angular": "frontend_angular","svelte": "frontend_svelte","next": "frontend_next","nextjs": "frontend_next",
    "nuxt": "frontend_nuxt","nuxtjs": "frontend_nuxt","astro": "frontend_astro","bootstrap": "frontend_bootstrap",
    "tailwind": "frontend_tailwind","mui": "frontend_mui","material ui": "frontend_mui","chakra ui": "frontend_chakraui",
    "ant design": "frontend_antdesign","jquery": "frontend_jquery",
    "laravel": "backend_laravel","codeigniter": "backend_codeigniter","express": "backend_express",
    "nestjs": "backend_nest","nest": "backend_nest","spring boot": "backend_springboot","springboot": "backend_springboot",
    "quarkus": "backend_quarkus","django": "backend_django","flask": "backend_flask","fiber": "backend_fiber",
    "gin": "backend_gin","rails": "backend_rails","ruby on rails": "backend_rails","echo": "backend_echo",
    "phoenix": "backend_phoenix","symfony": "backend_symfony",
    "flutter": "mobile_flutter","react native": "mobile_reactnative","swiftui": "mobile_swiftui",
    "jetpack compose": "mobile_jetpackcompose","xamarin": "mobile_xamarin","ionic": "mobile_ionic",
    "mysql": "database_mysql","postgresql": "database_postgresql","postgres": "database_postgresql",
    "mongo": "database_mongodb","mongodb": "database_mongodb","redis": "database_redis","oracle": "database_oracle",
    "sqlite": "database_sqlite","mariadb": "database_mariadb","cassandra": "database_cassandra",
    "neo4j": "database_neo4j","dynamodb": "database_dynamodb","supabase": "database_supabase","couchdb": "database_couchdb",
    "docker": "devops_docker","kubernetes": "devops_kubernetes","jenkins": "devops_jenkins","ci/cd": "devops_cicd",
    "terraform": "devops_terraform","ansible": "devops_ansible","aws": "devops_aws","gcp": "devops_gcp","azure": "devops_azure",
    "heroku": "devops_heroku","netlify": "devops_netlify","nginx": "devops_nginx","apache": "devops_apache",
    "github actions": "devops_githubactions","gitlab ci": "devops_gitlabci",
    "selenium": "testing_selenium","cypress": "testing_cypress","katalon": "testing_katalon",
    "robot framework": "testing_robotframework","postman": "testing_postman","jmeter": "testing_jmeter",
    "cucumber": "testing_cucumber","playwright": "testing_playwright","unit testing": "testing_unittest",
    "integration testing": "testing_integrationtest","manual testing": "testing_manualtest",
    "git": "versioncontrol_git","github": "versioncontrol_github","gitlab": "versioncontrol_gitlab",
    "bitbucket": "versioncontrol_bitbucket","svn": "versioncontrol_svn",
    "figma": "design_figma","canva": "design_canva","photoshop": "design_photoshop","adobe photoshop": "design_photoshop",
    "illustrator": "design_illustrator","adobe illustrator": "design_illustrator","corel": "design_coreldraw",
    "corel draw": "design_coreldraw","blender": "design_blender","sketch": "design_sketch","adobe xd": "design_adobexd",
    "microsoft office": "tool_office","ms. office": "tool_office","google suite": "tool_googleworkspace",
    "google workspace": "tool_googleworkspace","jira": "tool_jira","confluence": "tool_confluence",
    "trello": "tool_trello","notion": "tool_notion","slack": "tool_slack","miro": "tool_miro","visio": "tool_visio",
    "power bi": "tool_powerbi","tableau": "tool_tableau","excel": "tool_excel","word": "tool_word","powerpoint": "tool_powerpoint",
    "teamwork": "softskill_teamwork","leadership": "softskill_leadership","problem solving": "softskill_problemsolving",
    "communication": "softskill_communication","project management": "softskill_projectmanagement",
    "analytical thinking": "softskill_analyticalthinking","creativity": "softskill_creativity",
    "adaptability": "softskill_adaptability","critical thinking": "softskill_criticalthinking",
    "agile": "softskill_agile","scrum": "softskill_scrum","sdlc": "softskill_sdlc"
}

CERTIFICATION_SKILL_MAPPING = {
    "python": "cert_language_python","java": "cert_language_java","php": "cert_language_php","javascript": "cert_language_javascript",
    "typescript": "cert_language_typescript","golang": "cert_language_golang","go": "cert_language_golang","c": "cert_language_c",
    "c++": "cert_language_cpp","c#": "cert_language_csharp","kotlin": "cert_language_kotlin","swift": "cert_language_swift",
    "dart": "cert_language_dart","ruby": "cert_language_ruby","rust": "cert_language_rust","r": "cert_language_r","scala": "cert_language_scala",
    "flutter": "cert_mobile_flutter","android": "cert_mobile_android","ios": "cert_mobile_ios",
    "react": "cert_frontend_react","vue": "cert_frontend_vue","angular": "cert_frontend_angular",
    "laravel": "cert_backend_laravel","django": "cert_backend_django","flask": "cert_backend_flask","spring": "cert_backend_spring",
    "node": "cert_backend_node","express": "cert_backend_express",
    "mysql": "cert_database_mysql","postgres": "cert_database_postgresql","mongodb": "cert_database_mongodb","oracle": "cert_database_oracle",
    "sqlite": "cert_database_sqlite","redis": "cert_database_redis",
    "aws": "cert_cloud_aws","azure": "cert_cloud_azure","gcp": "cert_cloud_gcp","alibaba": "cert_cloud_alibaba","oracle cloud": "cert_cloud_oracle",
    "docker": "cert_devops_docker","kubernetes": "cert_devops_kubernetes","jenkins": "cert_devops_jenkins","terraform": "cert_devops_terraform",
    "ansible": "cert_devops_ansible","linux": "cert_devops_linux",
    "selenium": "cert_testing_selenium","cypress": "cert_testing_cypress","katalon": "cert_testing_katalon","jmeter": "cert_testing_jmeter",
    "istqb": "cert_testing_istqb","postman": "cert_testing_postman",
    "machine learning": "cert_data_ml","data science": "cert_data_ds","data analyst": "cert_data_analyst","big data": "cert_data_bigdata",
    "ai": "cert_data_ai","tensorflow": "cert_data_tensorflow","pytorch": "cert_data_pytorch",
    "ui/ux": "cert_design_uiux","figma": "cert_design_figma","adobe": "cert_design_adobe","canva": "cert_design_canva",
    "agile": "cert_pm_agile","scrum": "cert_pm_scrum","pmp": "cert_pm_pmp","product management": "cert_pm_productmanagement",
    "toefl": "cert_language_toefl","ielts": "cert_language_ielts","toeic": "cert_language_toeic","ef set": "cert_language_efset"
}

CERTIFICATION_ISSUER_MAPPING = {
    "google": "cert_issuer_google","aws": "cert_issuer_aws","microsoft": "cert_issuer_microsoft","oracle": "cert_issuer_oracle",
    "cisco": "cert_issuer_cisco","ibm": "cert_issuer_ibm","ec-council": "cert_issuer_eccouncil","huawei": "cert_issuer_huawei",
    "coursera": "cert_issuer_coursera","udemy": "cert_issuer_udemy","linkedin": "cert_issuer_linkedin","freecodecamp": "cert_issuer_freecodecamp",
    "datacamp": "cert_issuer_datacamp","sololearn": "cert_issuer_sololearn","edx": "cert_issuer_edx","dqlab": "cert_issuer_dqlab",
    "dicoding": "cert_issuer_dicoding","hackerrank": "cert_issuer_hackerrank","rakamin": "cert_issuer_rakamin","hacktiv8": "cert_issuer_hacktiv8",
    "binar": "cert_issuer_binar","alterra": "cert_issuer_alterra","buildwithangga": "cert_issuer_buildwithangga","purwadhika": "cert_issuer_purwadhika",
    "myskill": "cert_issuer_myskill","sanbercode": "cert_issuer_sanbercode","eduwork": "cert_issuer_eduwork","arkademi": "cert_issuer_arkademi",
    "bnsp": "cert_issuer_bnsp","kominfo": "cert_issuer_kominfo","digitalent": "cert_issuer_digitalent","idcamp": "cert_issuer_idcamp","bpptik": "cert_issuer_bpptik",
    "universitas": "cert_issuer_university","lsp": "cert_issuer_lsp","ieee": "cert_issuer_ieee","acm": "cert_issuer_acm"
}

MAIN_PROVINCES = {
    "jawa barat",
    "dki jakarta",
    "missing",
    "jawa timur",
    "jawa tengah",
    "banten",
    "daerah istimewa yogyakarta"
}

PROVINCE_ALIASES = {
    "dki jakarta": {"dki jakarta","jakarta","jakarta pusat","central jakarta","jakarta utara","north jakarta",
                    "jakarta barat","west jakarta","jakarta selatan","south jakarta","jakarta timur","east jakarta","dki"},
    "jawa barat": {"jawa barat","jabar","west java","bandung","bogor","depok","cimahi","bekasi","sukabumi","cirebon",
                "tasikmalaya","sumedang","majalengka","purwakarta","subang","garut","cianjur","karawang","indramayu",
                "pangandaran","kab. bandung","bandung barat"},
    "daerah istimewa yogyakarta": {"daerah istimewa yogyakarta","diy","yogyakarta","sleman","bantul","kulon progo","gunungkidul"},
    "jawa tengah": {"jawa tengah","jateng","central java","semarang","solo","surakarta","magelang","tegal","pekalongan","pemalang","brebes",
                    "banyumas","cilacap","purbalingga","banjarnegara","kebumen","purworejo","wonosobo","temanggung","kendal","batang",
                    "demak","jepara","kudus","blora","rembang","sragen","karanganyar","sukoharjo","boyolali","klaten","grobogan","salatiga"},
    "jawa timur": {"jawa timur","jatim","east java","surabaya","sidoarjo","gresik","lamongan","tuban","bojonegoro","mojokerto","jombang",
                "kediri","nganjuk","blitar","tulungagung","trenggalek","ponorogo","madiun","magetan","ngawi","malang","batu","pasuruan",
                "probolinggo","lumajang","jember","banyuwangi","situbondo","bondowoso","pacitan"},
    "banten": {"banten","serang","tangerang","tangerang selatan","south tangerang","cilegon","lebak","pandeglang"},
}

REGENCY_TO_PROVINCE = {
    "jakarta": "dki jakarta","jakarta pusat": "dki jakarta","jakarta utara": "dki jakarta","jakarta barat": "dki jakarta",
    "jakarta selatan": "dki jakarta","jakarta timur": "dki jakarta","tebet": "dki jakarta","kemanggisan": "dki jakarta",
    "setiabudi": "dki jakarta","matraman": "dki jakarta","kebon jeruk": "dki jakarta","lenteng agung": "dki jakarta",
    "serang": "banten","pandeglang": "banten","lebak": "banten","tangerang": "banten","tangerang selatan": "banten","cilegon": "banten",
    "bandung": "jawa barat","kabupaten bandung": "jawa barat","bandung barat": "jawa barat","bogor": "jawa barat","kabupaten bogor": "jawa barat",
    "kota bogor": "jawa barat","bekasi": "jawa barat","kabupaten bekasi": "jawa barat","kota bekasi": "jawa barat","cikarang": "jawa barat",
    "depok": "jawa barat","cirebon": "jawa barat","sukabumi": "jawa barat","tasikmalaya": "jawa barat","garut": "jawa barat","cianjur": "jawa barat",
    "sumedang": "jawa barat","majalengka": "jawa barat","purwakarta": "jawa barat","subang": "jawa barat","karawang": "jawa barat",
    "indramayu": "jawa barat","pangandaran": "jawa barat","padalarang": "jawa barat","rancaekek": "jawa barat","dayeuhkolot": "jawa barat",
    "yogyakarta": "daerah istimewa yogyakarta","sleman": "daerah istimewa yogyakarta","bantul": "daerah istimewa yogyakarta",
    "kulon progo": "daerah istimewa yogyakarta","gunungkidul": "daerah istimewa yogyakarta",
    "semarang": "jawa tengah","magelang": "jawa tengah","salatiga": "jawa tengah","surakarta": "jawa tengah","solo": "jawa tengah",
    "tegal": "jawa tengah","pekalongan": "jawa tengah","pemalang": "jawa tengah","brebes": "jawa tengah","banyumas": "jawa tengah",
    "cilacap": "jawa tengah","purbalingga": "jawa tengah","banjarnegara": "jawa tengah","kebumen": "jawa tengah","purworejo": "jawa tengah",
    "wonosobo": "jawa tengah","temanggung": "jawa tengah","kendal": "jawa tengah","batang": "jawa tengah","demak": "jawa tengah",
    "jepara": "jawa tengah","kudus": "jawa tengah","blora": "jawa tengah","rembang": "jawa tengah","sragen": "jawa tengah",
    "karanganyar": "jawa tengah","sukoharjo": "jawa tengah","boyolali": "jawa tengah","klaten": "jawa tengah","grobogan": "jawa tengah",
    "surabaya": "jawa timur","sidoarjo": "jawa timur","gresik": "jawa timur","lamongan": "jawa timur","tuban": "jawa timur",
    "bojonegoro": "jawa timur","mojokerto": "jawa timur","jombang": "jawa timur","kediri": "jawa timur","nganjuk": "jawa timur",
    "blitar": "jawa timur","tulungagung": "jawa timur","trenggalek": "jawa timur","ponorogo": "jawa timur","madiun": "jawa timur",
    "magetan": "jawa timur","ngawi": "jawa timur","malang": "jawa timur","batu": "jawa timur","pasuruan": "jawa timur",
    "probolinggo": "jawa timur","lumajang": "jawa timur","jember": "jawa timur","banyuwangi": "jawa timur","situbondo": "jawa timur",
    "bondowoso": "jawa timur","pacitan": "jawa timur",
}

TECH_STACK_CATEGORY = {
    "javascript": {
        "javascript", "java script", "js", "node", "node.js", "nodejs", "nest.js", "nest js",
        "react", "reactjs", "react js", "react.js", "react query", "redux", "typescript", 
        "next.js", "nextjs", "next js", "vue", "vue.js", "vuejs", "vue js", "vuex", "pinia",
        "angular", "jquery", "express", "express.js", "expressjs", "axios", "material ui", "nuxt.js", "nuxt js", "vite"
    },
    "sql": {
        "sql", "mysql", "mysql database", "mariadb", "postgres", "postgresql", "sqlite", 
        "sql server", "microsoft sql server", "oracle", "mongodb", "nosql", "firebase", 
        "redis", "graphql", "sequelize", "dbeaver", "prisma", "database"
    },
    "php": {
        "php", "laravel", "laravel framework", "symfony", "codeigniter", "codeigniter 3", 
        "wordpress", "katalon", "katalon studio", "cypress", "php native", "phpmyadmin", "xampp", "livewire"
    },
    "css": {
        "css", "css3", "tailwind", "tailwindcss", "tailwind css", "bootstrap", "boostrap", 
        "sass", "figma", "canva", "html", "html5", "html & css", "html/css", "material ui", "ui/ux", "ui/ux design", "uikit", "adobe xd"
    },
    "python": {
        "python", "py", "pandas", "django", "flask", "jupyter", "fastapi", "tensorflow", "machine learning"
    },
    "java": {
        "java", "spring", "spring boot", "springboot", "java spring boot", "kotlin", "android studio", 
        "flutter", "dart", "mvvm", "swift", "android", "android sdk", "retrofit", "jetpack compose", 
        "xcode", "swiftui", "clean architecture", "oop", "mvc", "microservices", "microservice"
    },
    "csharp": {
        "c#", "dotnet", ".net", ".net core", "asp.net", "visual studio code", "vscode"
    },
    "cpp": {"c++", "c"},
    "git": {
        "git", "github", "gitlab", "jira", "trello", "notion", "draw.io", "clickup", "bitbucket", 
        "confluence", "project management", "teamwork", "communication", "leadership", "time management", "public speaking"
    },
    "docker_devops": {
        "docker", "aws", "linux", "jenkins", "nginx", "kubernetes", "ci/cd", "gcp", "google cloud platform", 
        "rabbitmq", "fiber", "ubuntu", "windows", "apache", "mikrotik"
    },
    "office_tools": {
        "excel", "microsoft office", "microsoft excel", "microsoft word", "ms. office", 
        "powerpoint", "word", "adobe photoshop", "photoshop", "adobe illustrator", "power bi", "visio", "tableau"
    },
    "api_tools": {
        "rest api", "restful api", "restful apis", "rest apis", "swagger", "jwt", "json", "websocket", "socket.io", "grpc", "apollo server", "apollo client"
    },
    "testing_tools": {
        "selenium", "jmeter", "manual testing", "cypress", "katalon", "katalon studio", "appium"
    },
    "soft_skills": {
        "problem solving", "teamwork", "communication", "leadership", "time management", "public speaking", "agile", "scrum", "sdlc"
    },
    "design_tools": {
        "figma", "canva", "adobe photoshop", "adobe illustrator", "adobe xd", "ui/ux", "ui/ux design", "uikit", "draw.io"
    }
}

REGION_KEYWORDS = {
    "bandung": "bandung",
    "jakarta": "jakarta",
    "jawa barat": "jawa barat",
    "west java": "jawa barat",
    "jawa timur": "jawa timur",
    "east java": "jawa timur",
    "tangerang selatan": "tangerang selatan",
    "tanggerang selatan": "tangerang selatan",
    "tangerang": "tangerang",
    "bogor": "bogor",
    "bekasi": "bekasi",
    "semarang": "semarang",
    "depok": "depok",
    "surabaya": "surabaya",
    "cimahi": "cimahi",
    "cirebon": "cirebon",
    "makassar": "makassar",
    "sumatera": "sumatera",
    "banten": "banten",
    "sukabumi": "sukabumi",
    "malang": "malang",
    "medan": "medan",
    "sulawesi": "sulawesi",
}

UMR_MAPPING = {
    "jakarta": 5276007,
    "bandung": 3857861,
    "jawa barat": 2000000,
    "jawa timur": 2150000,
    "tangerang selatan": 4684376,
    "tangerang": 4684376,
    "bogor": 4637572,
    "bekasi": 4987861,
    "semarang": 3000000,
    "depok": 4560000,
    "surabaya": 4710000,
    "cimahi": 3500000,
    "cirebon": 2500000,
    "makassar": 3385000,
    "sumatera": 2700000,
    "banten": 3000000,
    "sukabumi": 3000000,
    "malang": 3100000,
    "medan": 3200000,
    "sulawesi": 3100000,
    "unknown": 3500000
}

EDUCATION_LEVELS = {
    "SMA/SMK": 1,
    "D1/D2/D3": 2,
    "S1": 3,
    "S2": 4,
}