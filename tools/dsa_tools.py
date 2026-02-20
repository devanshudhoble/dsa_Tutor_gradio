"""
DSA Tools for Google ADK Agent.
Each tool is a plain Python function with type hints and docstrings that ADK
automatically exposes to the LLM for tool-calling.

Tools (8 total):
    1. explain_dsa_concept       — Concept explainer with analogies
    2. analyze_complexity        — Time/space complexity analyzer
    3. get_leetcode_hints        — Progressive hints (3 levels)
    4. generate_test_cases       — Sample inputs/outputs for a problem
    5. suggest_similar_problems  — Related problems by difficulty
    6. answer_general_question   — Handle random CS/programming questions
    7. compare_approaches        — Compare two algorithmic strategies
    8. explain_python_concept    — Python-specific language features
"""


def explain_dsa_concept(concept: str) -> dict:
    """
    Explain a Data Structure or Algorithm concept in simple, beginner-friendly terms.
    Use this tool whenever the student asks about or needs to understand a DSA concept
    such as arrays, linked lists, hash tables, binary search, dynamic programming, etc.

    Args:
        concept: The DSA concept to explain (e.g., "binary search", "hash table", "dynamic programming")

    Returns:
        A dictionary with the concept name, explanation, and key points.
    """
    concepts = {
        "array": {
            "concept": "Array",
            "explanation": "An array is a collection of elements stored at contiguous memory locations. Think of it like a row of lockers — each locker has a number (index starting from 0) and can store one item.",
            "key_points": [
                "Access any element in O(1) using its index",
                "Insertion/deletion at the end is O(1), but O(n) in the middle",
                "Fixed size in most languages, but Python lists are dynamic",
            ],
            "common_problems": ["Two Sum", "Maximum Subarray", "Contains Duplicate"],
        },
        "linked list": {
            "concept": "Linked List",
            "explanation": "A linked list is a chain of nodes where each node contains data and a pointer to the next node. Like a treasure hunt where each clue points to the next location.",
            "key_points": [
                "Dynamic size — grows and shrinks easily",
                "No random access — must traverse from head",
                "Insertion/deletion at head is O(1)",
            ],
            "common_problems": ["Reverse Linked List", "Merge Two Sorted Lists", "Linked List Cycle"],
        },
        "stack": {
            "concept": "Stack",
            "explanation": "A stack follows LIFO (Last In, First Out). Like a stack of plates — you add and remove from the top only.",
            "key_points": [
                "Push (add) and Pop (remove) are both O(1)",
                "Used for undo operations, bracket matching, DFS",
                "Python: use list with append() and pop()",
            ],
            "common_problems": ["Valid Parentheses", "Min Stack", "Evaluate Reverse Polish Notation"],
        },
        "queue": {
            "concept": "Queue",
            "explanation": "A queue follows FIFO (First In, First Out). Like a line at a store — first person in line is served first.",
            "key_points": [
                "Enqueue (add to back) and Dequeue (remove from front) are O(1)",
                "Used for BFS, task scheduling, buffering",
                "Python: use collections.deque for efficient operations",
            ],
            "common_problems": ["Implement Queue using Stacks", "Number of Islands (BFS)", "Rotting Oranges"],
        },
        "hash table": {
            "concept": "Hash Table (Dictionary)",
            "explanation": "A hash table uses a hash function to map keys to values for fast lookups. Like a library catalog that tells you exactly where to find a book.",
            "key_points": [
                "Average O(1) for insert, delete, and lookup",
                "Python: built-in dict is a hash table",
                "Handles collisions via chaining or open addressing",
            ],
            "common_problems": ["Two Sum", "Group Anagrams", "Top K Frequent Elements"],
        },
        "binary search": {
            "concept": "Binary Search",
            "explanation": "Binary search works on sorted data by repeatedly dividing the search space in half. Like guessing a number between 1-100 by always guessing the middle.",
            "key_points": [
                "Requires sorted input",
                "Time complexity: O(log n) — very efficient",
                "Use two pointers: left and right, compute mid = (left + right) // 2",
            ],
            "common_problems": ["Binary Search", "Search Insert Position", "Find Minimum in Rotated Sorted Array"],
        },
        "recursion": {
            "concept": "Recursion",
            "explanation": "Recursion is when a function calls itself to solve smaller subproblems. Like Russian nesting dolls — each doll contains a smaller version of itself.",
            "key_points": [
                "Every recursion needs a BASE CASE to stop",
                "Each call adds to the call stack",
                "Can be converted to iteration using a stack",
            ],
            "common_problems": ["Fibonacci Number", "Power of Two", "Merge Sort"],
        },
        "dynamic programming": {
            "concept": "Dynamic Programming (DP)",
            "explanation": "DP solves complex problems by breaking them into overlapping subproblems and storing results to avoid redundant work. Like filling a table of solutions bottom-up.",
            "key_points": [
                "Two approaches: Top-Down (memoization) and Bottom-Up (tabulation)",
                "Look for: optimal substructure + overlapping subproblems",
                "Start with brute force recursion, then optimize",
            ],
            "common_problems": ["Climbing Stairs", "Coin Change", "Longest Common Subsequence"],
        },
        "two pointers": {
            "concept": "Two Pointers",
            "explanation": "Two pointers technique uses two indices to traverse data, often from opposite ends. Like two people walking towards each other on a path.",
            "key_points": [
                "Works on sorted arrays or linked lists",
                "Reduces O(n²) brute force to O(n)",
                "Common patterns: opposite direction, same direction (fast/slow)",
            ],
            "common_problems": ["Two Sum II", "Container With Most Water", "3Sum"],
        },
        "sliding window": {
            "concept": "Sliding Window",
            "explanation": "Sliding window maintains a window of elements that slides through the array. Like looking through a moving frame at a painting.",
            "key_points": [
                "Fixed size or variable size window",
                "Avoids recomputing from scratch — update incrementally",
                "Time complexity usually O(n)",
            ],
            "common_problems": ["Maximum Average Subarray", "Longest Substring Without Repeating Characters", "Minimum Window Substring"],
        },
        "binary tree": {
            "concept": "Binary Tree",
            "explanation": "A binary tree is a hierarchical structure where each node has at most two children (left and right). Like a family tree but each person has at most 2 children.",
            "key_points": [
                "Traversals: Inorder, Preorder, Postorder, Level-order",
                "BST (Binary Search Tree): left < root < right",
                "Height of balanced tree: O(log n)",
            ],
            "common_problems": ["Maximum Depth of Binary Tree", "Invert Binary Tree", "Validate BST"],
        },
        "graph": {
            "concept": "Graph",
            "explanation": "A graph consists of vertices (nodes) connected by edges. Like a social network where people are vertices and friendships are edges.",
            "key_points": [
                "Representations: Adjacency List (common) or Adjacency Matrix",
                "Traversals: BFS (queue) and DFS (stack/recursion)",
                "Can be directed or undirected, weighted or unweighted",
            ],
            "common_problems": ["Number of Islands", "Clone Graph", "Course Schedule"],
        },
        "heap": {
            "concept": "Heap (Priority Queue)",
            "explanation": "A heap is a tree-based structure where the parent is always larger (max-heap) or smaller (min-heap) than its children. Like a tournament bracket where the best player is always on top.",
            "key_points": [
                "Insert and extract-min/max in O(log n)",
                "Python: use heapq module (min-heap by default)",
                "Used for: top-K problems, scheduling, Dijkstra's algorithm",
            ],
            "common_problems": ["Kth Largest Element", "Merge K Sorted Lists", "Top K Frequent Elements"],
        },
        "trie": {
            "concept": "Trie (Prefix Tree)",
            "explanation": "A trie stores strings character by character in a tree. Like an auto-complete system — each node is a letter, and paths form words.",
            "key_points": [
                "Search/insert in O(length of word)",
                "Space-efficient for shared prefixes",
                "Used for: autocomplete, spell check, IP routing",
            ],
            "common_problems": ["Implement Trie", "Word Search II", "Design Search Autocomplete"],
        },
    }

    concept_lower = concept.lower().strip()
    for key, data in concepts.items():
        if key in concept_lower or concept_lower in key:
            return data

    return {
        "concept": concept.title(),
        "explanation": f"This is an important DSA concept. Let me explain {concept} in the context of the student's problem.",
        "key_points": [
            "Commonly used in coding interviews",
            "Practice with LeetCode problems to master it",
        ],
        "common_problems": [],
    }


def analyze_complexity(algorithm_description: str) -> dict:
    """
    Analyze the time and space complexity of an algorithm or code approach.
    Use this tool when explaining complexity of a solution or comparing approaches.

    Args:
        algorithm_description: Description of the algorithm or approach to analyze

    Returns:
        A dictionary with time complexity, space complexity, and explanation.
    """
    desc_lower = algorithm_description.lower()

    if any(w in desc_lower for w in ["nested loop", "two loops", "brute force", "n squared", "n^2"]):
        return {
            "algorithm": algorithm_description,
            "time_complexity": "O(n²)",
            "space_complexity": "O(1)",
            "explanation": "Nested loops iterate over the data twice, leading to quadratic time.",
            "can_optimize": True,
            "optimization_hint": "Consider using a hash map to reduce to O(n), or sorting + two pointers for O(n log n).",
        }
    elif any(w in desc_lower for w in ["binary search", "divide and conquer", "log n", "sorted"]):
        return {
            "algorithm": algorithm_description,
            "time_complexity": "O(log n)",
            "space_complexity": "O(1) iterative / O(log n) recursive",
            "explanation": "Binary search halves the search space each step.",
            "can_optimize": False,
            "optimization_hint": "O(log n) is already very efficient!",
        }
    elif any(w in desc_lower for w in ["hash map", "hash table", "dictionary", "set lookup"]):
        return {
            "algorithm": algorithm_description,
            "time_complexity": "O(n)",
            "space_complexity": "O(n)",
            "explanation": "Hash map provides O(1) average lookups. Single pass gives O(n) time.",
            "can_optimize": False,
            "optimization_hint": "This is the optimal time-space tradeoff for most lookup problems.",
        }
    elif any(w in desc_lower for w in ["sort", "merge sort", "quick sort", "n log n"]):
        return {
            "algorithm": algorithm_description,
            "time_complexity": "O(n log n)",
            "space_complexity": "O(n) for merge sort / O(log n) for quicksort",
            "explanation": "Comparison-based sorting has a lower bound of O(n log n).",
            "can_optimize": False,
            "optimization_hint": "O(n log n) is optimal for comparison-based sorting.",
        }
    elif any(w in desc_lower for w in ["single loop", "one pass", "linear", "sliding window", "two pointer"]):
        return {
            "algorithm": algorithm_description,
            "time_complexity": "O(n)",
            "space_complexity": "O(1)",
            "explanation": "A single pass through the data gives linear time.",
            "can_optimize": False,
            "optimization_hint": "O(n) with O(1) space is usually the best you can achieve!",
        }
    elif any(w in desc_lower for w in ["recursion", "fibonacci", "exponential", "2^n"]):
        return {
            "algorithm": algorithm_description,
            "time_complexity": "O(2^n)",
            "space_complexity": "O(n) call stack",
            "explanation": "Each recursive call branches into two more, leading to exponential growth.",
            "can_optimize": True,
            "optimization_hint": "Use Dynamic Programming to reduce to O(n).",
        }
    elif any(w in desc_lower for w in ["bfs", "dfs", "graph traversal"]):
        return {
            "algorithm": algorithm_description,
            "time_complexity": "O(V + E)",
            "space_complexity": "O(V)",
            "explanation": "Visit each vertex and edge once. Space for visited set and queue/stack.",
            "can_optimize": False,
            "optimization_hint": "O(V + E) is optimal for graph traversal.",
        }
    else:
        return {
            "algorithm": algorithm_description,
            "time_complexity": "Depends on implementation",
            "space_complexity": "Depends on data structures used",
            "explanation": "Let me analyze the specific approach in context.",
            "can_optimize": True,
            "optimization_hint": "Consider the number of loops, recursive calls, and extra data structures.",
        }


def get_leetcode_hints(problem_name: str, hint_level: int = 1) -> dict:
    """
    Provide progressive hints for a LeetCode-style problem without giving away the solution.
    Start with hint_level=1 (most vague), increase to 2 then 3 for more detail.

    Args:
        problem_name: Name of the LeetCode problem
        hint_level: Level of hint detail (1=basic, 2=approach, 3=pseudocode)

    Returns:
        A dictionary with hints and current level.
    """
    hints = {
        "two sum": {
            "difficulty": "Easy", "category": "Hash Table",
            "hints": [
                "Think about what information you need to find a pair. Can you avoid checking every pair?",
                "For each number, you need its complement (target - num). What data structure gives O(1) lookup?",
                "Use a hash map: for each num, check if (target - num) exists. If yes, return indices. If no, add num.",
            ],
        },
        "valid parentheses": {
            "difficulty": "Easy", "category": "Stack",
            "hints": [
                "What data structure follows Last-In-First-Out (LIFO)?",
                "Push opening brackets onto a stack. A closing bracket should match the top of the stack.",
                "Map closing→opening brackets. Pop on closing bracket, verify match. Stack must be empty at end.",
            ],
        },
        "reverse linked list": {
            "difficulty": "Easy", "category": "Linked List",
            "hints": [
                "You need to reverse all the arrows (next pointers). What three things do you need at each step?",
                "Track three nodes: previous, current, next. At each step, reverse current's pointer.",
                "Save next = curr.next, set curr.next = prev, advance: prev = curr, curr = next. Return prev.",
            ],
        },
        "binary search": {
            "difficulty": "Easy", "category": "Binary Search",
            "hints": [
                "The array is sorted. Can you eliminate half the elements with each comparison?",
                "Compare middle element with target. Target < mid → search left; target > mid → search right.",
                "left=0, right=len-1. While left <= right: mid = (left+right)//2. Update left or right.",
            ],
        },
        "maximum subarray": {
            "difficulty": "Medium", "category": "Dynamic Programming / Kadane's",
            "hints": [
                "At each position: extend the current subarray or start fresh?",
                "Kadane's: current_sum = max(num, current_sum + num), track max_sum.",
                "Init current_sum = max_sum = nums[0]. Loop from index 1, update both.",
            ],
        },
        "climbing stairs": {
            "difficulty": "Easy", "category": "Dynamic Programming",
            "hints": [
                "To reach step n, where could you have come from? Sound like a famous sequence?",
                "Fibonacci! dp[i] = dp[i-1] + dp[i-2]. Base: dp[1]=1, dp[2]=2.",
                "Optimize to O(1) space: keep prev2, prev1. current = prev1 + prev2.",
            ],
        },
        "merge two sorted lists": {
            "difficulty": "Easy", "category": "Linked List",
            "hints": [
                "Compare the heads. Which comes first?",
                "Use a dummy node. Compare l1 and l2 values, attach smaller, advance that pointer.",
                "dummy = ListNode(0), curr = dummy. While both exist: attach smaller. Then attach remainder.",
            ],
        },
        "number of islands": {
            "difficulty": "Medium", "category": "Graph / BFS / DFS",
            "hints": [
                "Each '1' is land. Connected '1's form an island. How do you find connected components?",
                "For each unvisited '1', start a BFS/DFS to mark all connected land as visited. Count starts.",
                "Loop grid. If cell == '1': islands += 1, BFS/DFS to mark neighbors. Use visited set or modify grid.",
            ],
        },
        "3sum": {
            "difficulty": "Medium", "category": "Two Pointers",
            "hints": [
                "Can you reduce this to a Two Sum problem?",
                "Sort the array. Fix one number, use two pointers for the remaining pair.",
                "For each i: left=i+1, right=end. If sum < 0 move left; if sum > 0 move right. Skip duplicates.",
            ],
        },
    }

    problem_lower = problem_name.lower().strip()
    hint_level = max(1, min(3, hint_level))

    for key, data in hints.items():
        if key in problem_lower or problem_lower in key:
            return {
                "problem": data.get("difficulty", "") + " — " + problem_name.title(),
                "category": data.get("category", "Unknown"),
                "hint_level": hint_level,
                "hint": data["hints"][hint_level - 1],
                "has_more_hints": hint_level < 3,
                "next_level": hint_level + 1 if hint_level < 3 else None,
            }

    return {
        "problem": problem_name.title(),
        "category": "General",
        "hint_level": hint_level,
        "hint": [
            "Understand the problem: inputs, outputs, constraints?",
            "Brute force first, then optimize. What data structure helps?",
            "Consider edge cases: empty input, single element, duplicates.",
        ][hint_level - 1],
        "has_more_hints": hint_level < 3,
        "next_level": hint_level + 1 if hint_level < 3 else None,
    }


def generate_test_cases(problem_name: str) -> dict:
    """
    Generate sample test cases (inputs and expected outputs) for a problem.
    Use this tool to help the student verify their solution.

    Args:
        problem_name: Name of the problem (e.g., "Two Sum")

    Returns:
        A dictionary with test cases.
    """
    test_cases = {
        "two sum": {
            "problem": "Two Sum",
            "function_signature": "def twoSum(nums: List[int], target: int) -> List[int]",
            "test_cases": [
                {"input": "nums = [2, 7, 11, 15], target = 9", "expected_output": "[0, 1]", "explanation": "2 + 7 = 9"},
                {"input": "nums = [3, 2, 4], target = 6", "expected_output": "[1, 2]", "explanation": "2 + 4 = 6"},
                {"input": "nums = [3, 3], target = 6", "expected_output": "[0, 1]", "explanation": "Duplicate values"},
            ],
        },
        "valid parentheses": {
            "problem": "Valid Parentheses",
            "function_signature": "def isValid(s: str) -> bool",
            "test_cases": [
                {"input": 's = "()"', "expected_output": "True", "explanation": "Simple pair"},
                {"input": 's = "()[]{}"', "expected_output": "True", "explanation": "Multiple types"},
                {"input": 's = "(]"', "expected_output": "False", "explanation": "Mismatched"},
            ],
        },
        "reverse linked list": {
            "problem": "Reverse Linked List",
            "function_signature": "def reverseList(head: ListNode) -> ListNode",
            "test_cases": [
                {"input": "[1, 2, 3, 4, 5]", "expected_output": "[5, 4, 3, 2, 1]", "explanation": "Standard"},
                {"input": "[1, 2]", "expected_output": "[2, 1]", "explanation": "Two elements"},
                {"input": "[]", "expected_output": "[]", "explanation": "Empty"},
            ],
        },
    }

    problem_lower = problem_name.lower().strip()
    for key, data in test_cases.items():
        if key in problem_lower or problem_lower in key:
            return data

    return {
        "problem": problem_name.title(),
        "function_signature": "Depends on the problem",
        "test_cases": [
            {"input": "Example input", "expected_output": "Example output", "explanation": "Create your own based on the problem"},
            {"input": "Edge case: empty/minimal input", "expected_output": "Handle gracefully", "explanation": "Always test edge cases"},
        ],
    }


def suggest_similar_problems(problem_name: str, difficulty: str = "any") -> dict:
    """
    Suggest similar LeetCode problems for practice.
    Use this at the end of a session to guide the student's learning path.

    Args:
        problem_name: Problem the student just solved
        difficulty: Filter - "easy", "medium", "hard", or "any"

    Returns:
        Similar problems grouped by difficulty.
    """
    similar = {
        "two sum": {
            "solved": "Two Sum", "concept": "Hash Table / Two Pointers",
            "similar_problems": [
                {"name": "Two Sum II (Sorted)", "difficulty": "Medium", "why": "Same idea but sorted — use two pointers"},
                {"name": "3Sum", "difficulty": "Medium", "why": "Extension: three numbers summing to zero"},
                {"name": "4Sum", "difficulty": "Medium", "why": "Further extension with four numbers"},
            ],
        },
        "valid parentheses": {
            "solved": "Valid Parentheses", "concept": "Stack",
            "similar_problems": [
                {"name": "Min Stack", "difficulty": "Medium", "why": "Stack with O(1) min"},
                {"name": "Generate Parentheses", "difficulty": "Medium", "why": "Generate valid combos with backtracking"},
                {"name": "Evaluate Reverse Polish Notation", "difficulty": "Medium", "why": "Classic stack problem"},
            ],
        },
        "reverse linked list": {
            "solved": "Reverse Linked List", "concept": "Linked List",
            "similar_problems": [
                {"name": "Reverse Linked List II", "difficulty": "Medium", "why": "Reverse a portion"},
                {"name": "Palindrome Linked List", "difficulty": "Easy", "why": "Uses reversal as sub-step"},
                {"name": "Merge Two Sorted Lists", "difficulty": "Easy", "why": "Fundamental linked list op"},
            ],
        },
    }

    problem_lower = problem_name.lower().strip()
    difficulty_lower = difficulty.lower().strip()

    for key, data in similar.items():
        if key in problem_lower or problem_lower in key:
            result = data.copy()
            if difficulty_lower != "any":
                result["similar_problems"] = [
                    p for p in data["similar_problems"] if p["difficulty"].lower() == difficulty_lower
                ]
            return result

    return {
        "solved": problem_name.title(), "concept": "General DSA",
        "similar_problems": [
            {"name": "Two Sum", "difficulty": "Easy", "why": "Great hash table starter"},
            {"name": "Valid Parentheses", "difficulty": "Easy", "why": "Classic stack problem"},
            {"name": "Binary Search", "difficulty": "Easy", "why": "Fundamental algorithm"},
        ],
    }


# ─── NEW TOOL 6: Answer General Questions ─────────────────────────────────────
def answer_general_question(question: str) -> dict:
    """
    Answer a general computer science, programming, or career question.
    Use this tool when the student asks something that is NOT a specific
    LeetCode problem or DSA concept — such as 'what is an API?',
    'how do interviews work?', 'what language should I learn?', etc.

    Args:
        question: The student's general question

    Returns:
        A dictionary with the topic, a brief answer, and related concepts.
    """
    q_lower = question.lower().strip()

    topics = {
        "api": {
            "topic": "APIs (Application Programming Interfaces)",
            "answer": "An API is a set of rules that lets different software programs communicate. Think of it as a waiter: you (client) give your order (request) to the waiter (API), who takes it to the kitchen (server) and brings back your food (response).",
            "related_concepts": ["REST APIs", "HTTP Methods (GET, POST)", "JSON", "Endpoints"],
        },
        "big o": {
            "topic": "Big O Notation",
            "answer": "Big O describes how an algorithm's runtime grows as input size grows. It tells you the WORST case. O(1) = constant, O(n) = linear, O(n²) = quadratic, O(log n) = logarithmic.",
            "related_concepts": ["Time Complexity", "Space Complexity", "Best/Average/Worst Case"],
        },
        "interview": {
            "topic": "Coding Interviews",
            "answer": "Coding interviews test problem-solving, not memorization. Steps: 1) Clarify the problem, 2) Discuss approach, 3) Code it, 4) Test with examples, 5) Analyze complexity. Practice on LeetCode, start with Easy, do 2-3 problems daily.",
            "related_concepts": ["Behavioral Questions", "System Design", "LeetCode Patterns"],
        },
        "language": {
            "topic": "Choosing a Programming Language",
            "answer": "For DSA/interviews: Python (concise, fast to write). For web: JavaScript. For systems: C++/Rust. For jobs: Python or Java have the most opportunities. Pick ONE and master it — the language matters less than problem-solving skills.",
            "related_concepts": ["Python", "JavaScript", "Java", "C++"],
        },
        "git": {
            "topic": "Git Version Control",
            "answer": "Git tracks changes to your code over time. Key commands: git init (start), git add (stage), git commit (save), git push (upload), git pull (download). Use branches for features, merge when done.",
            "related_concepts": ["GitHub", "Branches", "Pull Requests", "Merge Conflicts"],
        },
        "oop": {
            "topic": "Object-Oriented Programming (OOP)",
            "answer": "OOP organizes code into objects (instances of classes). Four pillars: 1) Encapsulation (bundling data+methods), 2) Inheritance (parent→child), 3) Polymorphism (many forms), 4) Abstraction (hiding complexity).",
            "related_concepts": ["Classes", "Inheritance", "Polymorphism", "Design Patterns"],
        },
        "debug": {
            "topic": "Debugging Techniques",
            "answer": "Debugging steps: 1) Read the error message carefully, 2) Add print statements to trace variables, 3) Use a debugger (breakpoints), 4) Rubber duck debugging (explain code to someone), 5) Check edge cases. Most bugs are off-by-one errors or wrong variable names.",
            "related_concepts": ["Print Debugging", "Breakpoints", "Stack Traces", "Edge Cases"],
        },
    }

    for key, data in topics.items():
        if key in q_lower:
            return data

    return {
        "topic": "General Question",
        "answer": f"Great question about '{question}'. Let me provide a clear, student-friendly explanation based on my knowledge.",
        "related_concepts": ["Feel free to ask follow-up questions!", "I can also help with DSA problems."],
    }


# ─── NEW TOOL 7: Compare Approaches ───────────────────────────────────────────
def compare_approaches(approach1: str, approach2: str) -> dict:
    """
    Compare two algorithmic approaches or data structures.
    Use this when the student asks 'which is better?' or 'what's the difference?'

    Args:
        approach1: First approach or data structure (e.g., "brute force", "hash map")
        approach2: Second approach or data structure (e.g., "sorting", "two pointers")

    Returns:
        A dictionary comparing the two approaches.
    """
    return {
        "approach1": approach1,
        "approach2": approach2,
        "comparison": {
            "approach1_pros": f"Advantages of {approach1}: depends on the specific problem context",
            "approach1_cons": f"Disadvantages of {approach1}: analyze based on complexity",
            "approach2_pros": f"Advantages of {approach2}: depends on the specific problem context",
            "approach2_cons": f"Disadvantages of {approach2}: analyze based on complexity",
        },
        "recommendation": "The best approach depends on the constraints. Consider: input size, memory limits, and whether the input is sorted/structured.",
        "tip": "Always start with the simpler approach (even if slower), then optimize.",
    }


# ─── NEW TOOL 8: Explain Python Concept ───────────────────────────────────────
def explain_python_concept(concept: str) -> dict:
    """
    Explain a Python-specific programming concept.
    Use this when the student asks about Python syntax, features, or best practices
    that are not specifically about DSA — such as 'what are list comprehensions?',
    'how do decorators work?', 'what is a lambda?', etc.

    Args:
        concept: The Python concept to explain

    Returns:
        A dictionary with explanation, example code, and tips.
    """
    concepts = {
        "list comprehension": {
            "concept": "List Comprehension",
            "explanation": "A concise way to create lists. Instead of a for loop, write it in one line: [expression for item in iterable if condition]",
            "example": "squares = [x**2 for x in range(10)]  # [0, 1, 4, 9, 16, ...]",
            "tip": "Use for simple transformations. For complex logic, use a regular loop.",
        },
        "lambda": {
            "concept": "Lambda Functions",
            "explanation": "Anonymous one-line functions. Syntax: lambda args: expression. Often used with sort(), map(), filter().",
            "example": "sorted(pairs, key=lambda x: x[1])  # sort by second element",
            "tip": "Use for short callbacks. For anything complex, use a regular def function.",
        },
        "decorator": {
            "concept": "Decorators",
            "explanation": "A decorator wraps a function to add behavior without modifying it. Uses @syntax. Common uses: logging, timing, caching (@lru_cache).",
            "example": "@lru_cache(maxsize=None)  # memoization decorator for DP\ndef fib(n): return n if n < 2 else fib(n-1) + fib(n-2)",
            "tip": "functools.lru_cache is a game-changer for recursive DP problems!",
        },
        "dictionary": {
            "concept": "Python Dictionaries",
            "explanation": "Key-value pairs with O(1) average lookup. Created with {} or dict(). Use .get(key, default) to avoid KeyError.",
            "example": "counts = {}\nfor c in s:\n    counts[c] = counts.get(c, 0) + 1",
            "tip": "Use collections.Counter for counting, collections.defaultdict for default values.",
        },
        "set": {
            "concept": "Python Sets",
            "explanation": "Unordered collection of unique elements. O(1) add, remove, lookup. Created with set() or {1, 2, 3}.",
            "example": "seen = set()\nfor num in nums:\n    if num in seen: return True\n    seen.add(num)",
            "tip": "Use sets for membership testing — much faster than checking a list!",
        },
        "deque": {
            "concept": "collections.deque",
            "explanation": "Double-ended queue. O(1) append/pop from BOTH ends. Use for BFS queues and sliding windows.",
            "example": "from collections import deque\nq = deque([1, 2, 3])\nq.appendleft(0)  # [0, 1, 2, 3]\nq.pop()          # 3",
            "tip": "Always use deque instead of list for BFS — list.pop(0) is O(n)!",
        },
        "slicing": {
            "concept": "Python Slicing",
            "explanation": "Extract parts of lists/strings with [start:stop:step]. Negative indices count from the end.",
            "example": "s = 'hello'\ns[::-1]    # 'olleh' — reverse\ns[1:4]     # 'ell'\nnums[-3:]  # last 3 elements",
            "tip": "s[::-1] is the Pythonic way to reverse a string!",
        },
        "enumerate": {
            "concept": "enumerate()",
            "explanation": "Get both index AND value while iterating. Cleaner than using range(len(...)).",
            "example": "for i, val in enumerate(nums):\n    print(f'Index {i}: {val}')",
            "tip": "Always prefer enumerate over range(len(x)) — it's more Pythonic.",
        },
    }

    concept_lower = concept.lower().strip()
    for key, data in concepts.items():
        if key in concept_lower or concept_lower in key:
            return data

    return {
        "concept": concept.title(),
        "explanation": f"Let me explain {concept} in Python.",
        "example": "# I'll provide a relevant code example",
        "tip": "Check the Python docs for more details: docs.python.org",
    }
