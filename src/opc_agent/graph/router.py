import re





def route_task(user_input: str) -> str:

    text = user_input.lower().strip()



    # 1. Log / EDA error diagnosis

    log_keywords = [

        "traceback",

        "drc",

        "lvs",

        "ncc",

        "spice",

        "cuda error",

        "gpu out of memory",

        "permission denied",

        "no such file",

        "mismatch",

        "failed",

        "aborted",

        "floating node",

        "model not found",

        "singular matrix",

    ]



    # 2. Process data analysis

    data_keywords = [

        ".csv",

        "wafer_process_data",

        "process data",

        "correlation",

        "feature importance",

        "outlier",

        "abnormal wafer",

        "defect_count",

        "cd_error",

        "overlay_error",

        "which parameters",

        "related to yield",

        "yield degradation",

        "yield loss",

        "analyze wafer",

        "analyze csv",

    ]



    # 3. Code optimization

    # 不要用 "for "、"import " 這種太寬鬆的 keyword，

    # 因為自然語言裡也會出現 for / important / import 等字。

    code_keywords = [

        "optimize this code",

        "optimize the code",

        "runtime bottleneck",

        "slow code",

        "performance bottleneck",

        "time complexity",

        "space complexity",

        "nested loop",

        "code optimization",

        "vectorization",

        "multiprocessing",

        "cupy",

        "cuda code",

    ]



    # 明確判斷是否像 Python code

    code_patterns = [

        r"```python",

        r"\bdef\s+\w+\s*\(",

        r"\bclass\s+\w+",

        r"^\s*for\s+\w+\s+in\s+",

        r"^\s*while\s+.+:",

        r"^\s*import\s+\w+",

        r"^\s*from\s+\w+",

        r"np\.",

        r"pd\.",

        r"\.read_csv\(",

    ]



    # Log 優先

    if any(keyword in text for keyword in log_keywords):

        return "log"



    # Data 第二

    if any(keyword in text for keyword in data_keywords):

        return "data"



    # Code 第三：只有明確像 code 或明確問 code optimization 才進 code

    if any(keyword in text for keyword in code_keywords):

        return "code"



    for pattern in code_patterns:

        if re.search(pattern, user_input, flags=re.MULTILINE | re.IGNORECASE):

            return "code"



    # 其他預設都走 RAG

    return "rag"
