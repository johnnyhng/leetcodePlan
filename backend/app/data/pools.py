# backend/app/data/pools.py
# Curated lists of LeetCode problems for generating the study plan.

TOPIC_POOLS = [
    {
        "topic": "Array & Two Pointers",
        "days": 7,
        "problems": [
            {"id": 26, "title": "Remove Duplicates from Sorted Array", "difficulty": "Easy", "url": "https://leetcode.com/problems/remove-duplicates-from-sorted-array/", "tags": ["two-pointers"]},
            {"id": 283, "title": "Move Zeroes", "difficulty": "Easy", "url": "https://leetcode.com/problems/move-zeroes/", "tags": ["two-pointers"]},
            {"id": 977, "title": "Squares of a Sorted Array", "difficulty": "Easy", "url": "https://leetcode.com/problems/squares-of-a-sorted-array/", "tags": ["two-pointers"]},
            {"id": 1, "title": "Two Sum", "difficulty": "Easy", "url": "https://leetcode.com/problems/two-sum/"},
            {"id": 88, "title": "Merge Sorted Array", "difficulty": "Easy", "url": "https://leetcode.com/problems/merge-sorted-array/"},
            {"id": 80, "title": "Remove Duplicates from Sorted Array II", "difficulty": "Medium", "url": "https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/", "tags": ["two-pointers", "follow-up"]},
            {"id": 11, "title": "Container With Most Water", "difficulty": "Medium", "url": "https://leetcode.com/problems/container-with-most-water/", "tags": ["two-pointers"]},
            {"id": 15, "title": "3Sum", "difficulty": "Medium", "url": "https://leetcode.com/problems/3sum/", "tags": ["two-pointers"]},
            {"id": 18, "title": "4Sum", "difficulty": "Medium", "url": "https://leetcode.com/problems/4sum/", "tags": ["two-pointers"]},
            {"id": 167, "title": "Two Sum II - Input Array Is Sorted", "difficulty": "Medium", "url": "https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/", "tags": ["two-pointers"]},
            {"id": 42, "title": "Trapping Rain Water", "difficulty": "Hard", "url": "https://leetcode.com/problems/trapping-rain-water/", "tags": ["two-pointers"]},
            {"id": 128, "title": "Longest Consecutive Sequence", "difficulty": "Medium", "url": "https://leetcode.com/problems/longest-consecutive-sequence/"},
            {"id": 238, "title": "Product of Array Except Self", "difficulty": "Medium", "url": "https://leetcode.com/problems/product-of-array-except-self/"},
            {"id": 4, "title": "Median of Two Sorted Arrays", "difficulty": "Hard", "url": "https://leetcode.com/problems/median-of-two-sorted-arrays/"},
        ],
        "spare": [
            {"id": 27, "title": "Remove Element", "difficulty": "Easy", "url": "https://leetcode.com/problems/remove-element/"},
            {"id": 16, "title": "3Sum Closest", "difficulty": "Medium", "url": "https://leetcode.com/problems/3sum-closest/"},
        ]
    },
    {
        "topic": "Sliding Window",
        "days": 7,
        "problems": [
            {"id": 219, "title": "Contains Duplicate II", "difficulty": "Easy", "url": "https://leetcode.com/problems/contains-duplicate-ii/"},
            {"id": 643, "title": "Maximum Average Subarray I", "difficulty": "Easy", "url": "https://leetcode.com/problems/maximum-average-subarray-i/"},
            {"id": 121, "title": "Best Time to Buy and Sell Stock", "difficulty": "Easy", "url": "https://leetcode.com/problems/best-time-to-buy-and-sell-stock/"},
            {"id": 3, "title": "Longest Substring Without Repeating Characters", "difficulty": "Medium", "url": "https://leetcode.com/problems/longest-substring-without-repeating-characters/"},
            {"id": 209, "title": "Minimum Size Subarray Sum", "difficulty": "Medium", "url": "https://leetcode.com/problems/minimum-size-subarray-sum/"},
            {"id": 438, "title": "Find All Anagrams in a String", "difficulty": "Medium", "url": "https://leetcode.com/problems/find-all-anagrams-in-a-string/"},
            {"id": 567, "title": "Permutation in String", "difficulty": "Medium", "url": "https://leetcode.com/problems/permutation-in-string/", "tags": ["follow-up"]},
            {"id": 76, "title": "Minimum Window Substring", "difficulty": "Hard", "url": "https://leetcode.com/problems/minimum-window-substring/"},
            {"id": 424, "title": "Longest Repeating Character Replacement", "difficulty": "Medium", "url": "https://leetcode.com/problems/longest-repeating-character-replacement/"},
            {"id": 1004, "title": "Max Consecutive Ones III", "difficulty": "Medium", "url": "https://leetcode.com/problems/max-consecutive-ones-iii/"},
            {"id": 239, "title": "Sliding Window Maximum", "difficulty": "Hard", "url": "https://leetcode.com/problems/sliding-window-maximum/"},
        ],
        "spare": [
            {"id": 1456, "title": "Maximum Number of Vowels in a Substring of Given Length", "difficulty": "Medium", "url": "https://leetcode.com/problems/maximum-number-of-vowels-in-a-substring-of-given-length/"},
            {"id": 30, "title": "Substring with Concatenation of All Words", "difficulty": "Hard", "url": "https://leetcode.com/problems/substring-with-concatenation-of-all-words/"},
        ]
    },
    {
        "topic": "Hash Table & Set",
        "days": 7,
        "problems": [
            {"id": 217, "title": "Contains Duplicate", "difficulty": "Easy", "url": "https://leetcode.com/problems/contains-duplicate/"},
            {"id": 242, "title": "Valid Anagram", "difficulty": "Easy", "url": "https://leetcode.com/problems/valid-anagram/"},
            {"id": 349, "title": "Intersection of Two Arrays", "difficulty": "Easy", "url": "https://leetcode.com/problems/intersection-of-two-arrays/"},
            {"id": 202, "title": "Happy Number", "difficulty": "Easy", "url": "https://leetcode.com/problems/happy-number/"},
            {"id": 49, "title": "Group Anagrams", "difficulty": "Medium", "url": "https://leetcode.com/problems/group-anagrams/"},
            {"id": 383, "title": "Ransom Note", "difficulty": "Easy", "url": "https://leetcode.com/problems/ransom-note/"},
            {"id": 128, "title": "Longest Consecutive Sequence", "difficulty": "Medium", "url": "https://leetcode.com/problems/longest-consecutive-sequence/"},
            {"id": 560, "title": "Subarray Sum Equals K", "difficulty": "Medium", "url": "https://leetcode.com/problems/subarray-sum-equals-k/"},
            {"id": 454, "title": "4Sum II", "difficulty": "Medium", "url": "https://leetcode.com/problems/4sum-ii/"},
            {"id": 36, "title": "Valid Sudoku", "difficulty": "Medium", "url": "https://leetcode.com/problems/valid-sudoku/"},
            {"id": 41, "title": "First Missing Positive", "difficulty": "Hard", "url": "https://leetcode.com/problems/first-missing-positive/"},
            {"id": 149, "title": "Max Points on a Line", "difficulty": "Hard", "url": "https://leetcode.com/problems/max-points-on-a-line/"},
        ],
        "spare": [
            {"id": 771, "title": "Jewels and Stones", "difficulty": "Easy", "url": "https://leetcode.com/problems/jewels-and-stones/"},
            {"id": 350, "title": "Intersection of Two Arrays II", "difficulty": "Easy", "url": "https://leetcode.com/problems/intersection-of-two-arrays-ii/"},
        ]
    },
    {
        "topic": "Stack / Queue / Monotonic Stack",
        "days": 7,
        "problems": [
            {"id": 20, "title": "Valid Parentheses", "difficulty": "Easy", "url": "https://leetcode.com/problems/valid-parentheses/"},
            {"id": 225, "title": "Implement Stack using Queues", "difficulty": "Easy", "url": "https://leetcode.com/problems/implement-stack-using-queues/"},
            {"id": 232, "title": "Implement Queue using Stacks", "difficulty": "Easy", "url": "https://leetcode.com/problems/implement-queue-using-stacks/"},
            {"id": 155, "title": "Min Stack", "difficulty": "Medium", "url": "https://leetcode.com/problems/min-stack/"},
            {"id": 150, "title": "Evaluate Reverse Polish Notation", "difficulty": "Medium", "url": "https://leetcode.com/problems/evaluate-reverse-polish-notation/"},
            {"id": 739, "title": "Daily Temperatures", "difficulty": "Medium", "url": "https://leetcode.com/problems/daily-temperatures/"},
            {"id": 496, "title": "Next Greater Element I", "difficulty": "Easy", "url": "https://leetcode.com/problems/next-greater-element-i/"},
            {"id": 503, "title": "Next Greater Element II", "difficulty": "Medium", "url": "https://leetcode.com/problems/next-greater-element-ii/", "tags": ["follow-up"]},
            {"id": 84, "title": "Largest Rectangle in Histogram", "difficulty": "Hard", "url": "https://leetcode.com/problems/largest-rectangle-in-histogram/"},
            {"id": 85, "title": "Maximal Rectangle", "difficulty": "Hard", "url": "https://leetcode.com/problems/maximal-rectangle/", "tags": ["follow-up"]},
            {"id": 239, "title": "Sliding Window Maximum", "difficulty": "Hard", "url": "https://leetcode.com/problems/sliding-window-maximum/"},
        ],
        "spare": [
            {"id": 682, "title": "Baseball Game", "difficulty": "Easy", "url": "https://leetcode.com/problems/baseball-game/"},
            {"id": 394, "title": "Decode String", "difficulty": "Medium", "url": "https://leetcode.com/problems/decode-string/"},
        ]
    },
    {
        "topic": "Linked List",
        "days": 7,
        "problems": [
            {"id": 206, "title": "Reverse Linked List", "difficulty": "Easy", "url": "https://leetcode.com/problems/reverse-linked-list/"},
            {"id": 21, "title": "Merge Two Sorted Lists", "difficulty": "Easy", "url": "https://leetcode.com/problems/merge-two-sorted-lists/"},
            {"id": 83, "title": "Remove Duplicates from Sorted List", "difficulty": "Easy", "url": "https://leetcode.com/problems/remove-duplicates-from-sorted-list/"},
            {"id": 160, "title": "Intersection of Two Linked Lists", "difficulty": "Easy", "url": "https://leetcode.com/problems/intersection-of-two-linked-lists/"},
            {"id": 141, "title": "Linked List Cycle", "difficulty": "Easy", "url": "https://leetcode.com/problems/linked-list-cycle/"},
            {"id": 142, "title": "Linked List Cycle II", "difficulty": "Medium", "url": "https://leetcode.com/problems/linked-list-cycle-ii/", "tags": ["follow-up"]},
            {"id": 2, "title": "Add Two Numbers", "difficulty": "Medium", "url": "https://leetcode.com/problems/add-two-numbers/"},
            {"id": 19, "title": "Remove Nth Node From End of List", "difficulty": "Medium", "url": "https://leetcode.com/problems/remove-nth-node-from-end-of-list/"},
            {"id": 92, "title": "Reverse Linked List II", "difficulty": "Medium", "url": "https://leetcode.com/problems/reverse-linked-list-ii/"},
            {"id": 23, "title": "Merge k Sorted Lists", "difficulty": "Hard", "url": "https://leetcode.com/problems/merge-k-sorted-lists/"},
            {"id": 25, "title": "Reverse Nodes in k-Group", "difficulty": "Hard", "url": "https://leetcode.com/problems/reverse-nodes-in-k-group/"},
            {"id": 146, "title": "LRU Cache", "difficulty": "Medium", "url": "https://leetcode.com/problems/lru-cache/"},
            {"id": 138, "title": "Copy List with Random Pointer", "difficulty": "Medium", "url": "https://leetcode.com/problems/copy-list-with-random-pointer/"},
        ],
        "spare": [
            {"id": 203, "title": "Remove Linked List Elements", "difficulty": "Easy", "url": "https://leetcode.com/problems/remove-linked-list-elements/"},
            {"id": 234, "title": "Palindrome Linked List", "difficulty": "Easy", "url": "https://leetcode.com/problems/palindrome-linked-list/"},
        ]
    },
    {
        "topic": "Binary Tree + BST",
        "days": 10,
        "problems": [
            {"id": 144, "title": "Binary Tree Preorder Traversal", "difficulty": "Easy", "url": "https://leetcode.com/problems/binary-tree-preorder-traversal/"},
            {"id": 94, "title": "Binary Tree Inorder Traversal", "difficulty": "Easy", "url": "https://leetcode.com/problems/binary-tree-inorder-traversal/"},
            {"id": 145, "title": "Binary Tree Postorder Traversal", "difficulty": "Easy", "url": "https://leetcode.com/problems/binary-tree-postorder-traversal/"},
            {"id": 102, "title": "Binary Tree Level Order Traversal", "difficulty": "Medium", "url": "https://leetcode.com/problems/binary-tree-level-order-traversal/"},
            {"id": 104, "title": "Maximum Depth of Binary Tree", "difficulty": "Easy", "url": "https://leetcode.com/problems/maximum-depth-of-binary-tree/"},
            {"id": 226, "title": "Invert Binary Tree", "difficulty": "Easy", "url": "https://leetcode.com/problems/invert-binary-tree/"},
            {"id": 101, "title": "Symmetric Tree", "difficulty": "Easy", "url": "https://leetcode.com/problems/symmetric-tree/"},
            {"id": 110, "title": "Balanced Binary Tree", "difficulty": "Easy", "url": "https://leetcode.com/problems/balanced-binary-tree/"},
            {"id": 543, "title": "Diameter of Binary Tree", "difficulty": "Easy", "url": "https://leetcode.com/problems/diameter-of-binary-tree/"},
            {"id": 236, "title": "Lowest Common Ancestor of a Binary Tree", "difficulty": "Medium", "url": "https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/"},
            {"id": 235, "title": "Lowest Common Ancestor of a Binary Search Tree", "difficulty": "Easy", "url": "https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/", "tags": ["follow-up"]},
            {"id": 98, "title": "Validate Binary Search Tree", "difficulty": "Medium", "url": "https://leetcode.com/problems/validate-binary-search-tree/"},
            {"id": 105, "title": "Construct Binary Tree from Preorder and Inorder Traversal", "difficulty": "Medium", "url": "https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/"},
            {"id": 114, "title": "Flatten Binary Tree to Linked List", "difficulty": "Medium", "url": "https://leetcode.com/problems/flatten-binary-tree-to-linked-list/"},
            {"id": 230, "title": "Kth Smallest Element in a BST", "difficulty": "Medium", "url": "https://leetcode.com/problems/kth-smallest-element-in-a-bst/"},
            {"id": 124, "title": "Binary Tree Maximum Path Sum", "difficulty": "Hard", "url": "https://leetcode.com/problems/binary-tree-maximum-path-sum/"},
            {"id": 297, "title": "Serialize and Deserialize Binary Tree", "difficulty": "Hard", "url": "https://leetcode.com/problems/serialize-and-deserialize-binary-tree/"},
        ],
        "spare": [
            {"id": 100, "title": "Same Tree", "difficulty": "Easy", "url": "https://leetcode.com/problems/same-tree/"},
            {"id": 111, "title": "Minimum Depth of Binary Tree", "difficulty": "Easy", "url": "https://leetcode.com/problems/minimum-depth-of-binary-tree/"},
        ]
    },
    {
        "topic": "Binary Search / Divide & Conquer",
        "days": 7,
        "problems": [
            {"id": 704, "title": "Binary Search", "difficulty": "Easy", "url": "https://leetcode.com/problems/binary-search/"},
            {"id": 35, "title": "Search Insert Position", "difficulty": "Easy", "url": "https://leetcode.com/problems/search-insert-position/"},
            {"id": 34, "title": "Find First and Last Position of Element in Sorted Array", "difficulty": "Medium", "url": "https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/"},
            {"id": 33, "title": "Search in Rotated Sorted Array", "difficulty": "Medium", "url": "https://leetcode.com/problems/search-in-rotated-sorted-array/"},
            {"id": 81, "title": "Search in Rotated Sorted Array II", "difficulty": "Medium", "url": "https://leetcode.com/problems/search-in-rotated-sorted-array-ii/", "tags": ["follow-up"]},
            {"id": 153, "title": "Find Minimum in Rotated Sorted Array", "difficulty": "Medium", "url": "https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/"},
            {"id": 162, "title": "Find Peak Element", "difficulty": "Medium", "url": "https://leetcode.com/problems/find-peak-element/"},
            {"id": 4, "title": "Median of Two Sorted Arrays", "difficulty": "Hard", "url": "https://leetcode.com/problems/median-of-two-sorted-arrays/"},
            {"id": 74, "title": "Search a 2D Matrix", "difficulty": "Medium", "url": "https://leetcode.com/problems/search-a-2d-matrix/"},
            {"id": 240, "title": "Search a 2D Matrix II", "difficulty": "Medium", "url": "https://leetcode.com/problems/search-a-2d-matrix-ii/", "tags": ["follow-up"]},
            {"id": 50, "title": "Pow(x, n)", "difficulty": "Medium", "url": "https://leetcode.com/problems/powx-n/"},
        ],
        "spare": [
            {"id": 69, "title": "Sqrt(x)", "difficulty": "Easy", "url": "https://leetcode.com/problems/sqrtx/"},
            {"id": 374, "title": "Guess Number Higher or Lower", "difficulty": "Easy", "url": "https://leetcode.com/problems/guess-number-higher-or-lower/"},
        ]
    },
    {
        "topic": "Graph (BFS/DFS/Topological)",
        "days": 7,
        "problems": [
            {"id": 733, "title": "Flood Fill", "difficulty": "Easy", "url": "https://leetcode.com/problems/flood-fill/"},
            {"id": 200, "title": "Number of Islands", "difficulty": "Medium", "url": "https://leetcode.com/problems/number-of-islands/"},
            {"id": 695, "title": "Max Area of Island", "difficulty": "Medium", "url": "https://leetcode.com/problems/max-area-of-island/", "tags": ["follow-up"]},
            {"id": 133, "title": "Clone Graph", "difficulty": "Medium", "url": "https://leetcode.com/problems/clone-graph/"},
            {"id": 547, "title": "Number of Provinces", "difficulty": "Medium", "url": "https://leetcode.com/problems/number-of-provinces/"},
            {"id": 207, "title": "Course Schedule", "difficulty": "Medium", "url": "https://leetcode.com/problems/course-schedule/"},
            {"id": 210, "title": "Course Schedule II", "difficulty": "Medium", "url": "https://leetcode.com/problems/course-schedule-ii/", "tags": ["follow-up"]},
            {"id": 79, "title": "Word Search", "difficulty": "Medium", "url": "https://leetcode.com/problems/word-search/"},
            {"id": 417, "title": "Pacific Atlantic Water Flow", "difficulty": "Medium", "url": "https://leetcode.com/problems/pacific-atlantic-water-flow/"},
            {"id": 127, "title": "Word Ladder", "difficulty": "Hard", "url": "https://leetcode.com/problems/word-ladder/"},
            {"id": 322, "title": "Coin Change", "difficulty": "Medium", "url": "https://leetcode.com/problems/coin-change/"},
        ],
        "spare": [
            {"id": 994, "title": "Rotting Oranges", "difficulty": "Medium", "url": "https://leetcode.com/problems/rotting-oranges/"},
            {"id": 78, "title": "Subsets", "difficulty": "Medium", "url": "https://leetcode.com/problems/subsets/"},
        ]
    },
    {
        "topic": "Heap / Priority Queue / Top K",
        "days": 7,
        "problems": [
            {"id": 703, "title": "Kth Largest Element in a Stream", "difficulty": "Easy", "url": "https://leetcode.com/problems/kth-largest-element-in-a-stream/"},
            {"id": 1046, "title": "Last Stone Weight", "difficulty": "Easy", "url": "https://leetcode.com/problems/last-stone-weight/"},
            {"id": 215, "title": "Kth Largest Element in an Array", "difficulty": "Medium", "url": "https://leetcode.com/problems/kth-largest-element-in-an-array/"},
            {"id": 973, "title": "K Closest Points to Origin", "difficulty": "Medium", "url": "https://leetcode.com/problems/k-closest-points-to-origin/"},
            {"id": 347, "title": "Top K Frequent Elements", "difficulty": "Medium", "url": "https://leetcode.com/problems/top-k-frequent-elements/"},
            {"id": 692, "title": "Top K Frequent Words", "difficulty": "Medium", "url": "https://leetcode.com/problems/top-k-frequent-words/", "tags": ["follow-up"]},
            {"id": 295, "title": "Find Median from Data Stream", "difficulty": "Hard", "url": "https://leetcode.com/problems/find-median-from-data-stream/"},
            {"id": 23, "title": "Merge k Sorted Lists", "difficulty": "Hard", "url": "https://leetcode.com/problems/merge-k-sorted-lists/"},
            {"id": 378, "title": "Kth Smallest Element in a Sorted Matrix", "difficulty": "Medium", "url": "https://leetcode.com/problems/kth-smallest-element-in-a-sorted-matrix/"},
        ],
        "spare": [
            {"id": 253, "title": "Meeting Rooms II", "difficulty": "Medium", "url": "https://leetcode.com/problems/meeting-rooms-ii/"},
            {"id": 767, "title": "Reorganize String", "difficulty": "Medium", "url": "https://leetcode.com/problems/reorganize-string/"},
        ]
    },
    {
        "topic": "Dynamic Programming",
        "days": 10,
        "problems": [
            {"id": 70, "title": "Climbing Stairs", "difficulty": "Easy", "url": "https://leetcode.com/problems/climbing-stairs/"},
            {"id": 509, "title": "Fibonacci Number", "difficulty": "Easy", "url": "https://leetcode.com/problems/fibonacci-number/"},
            {"id": 1137, "title": "N-th Tribonacci Number", "difficulty": "Easy", "url": "https://leetcode.com/problems/n-th-tribonacci-number/", "tags": ["follow-up"]},
            {"id": 198, "title": "House Robber", "difficulty": "Medium", "url": "https://leetcode.com/problems/house-robber/"},
            {"id": 213, "title": "House Robber II", "difficulty": "Medium", "url": "https://leetcode.com/problems/house-robber-ii/", "tags": ["follow-up"]},
            {"id": 62, "title": "Unique Paths", "difficulty": "Medium", "url": "https://leetcode.com/problems/unique-paths/"},
            {"id": 63, "title": "Unique Paths II", "difficulty": "Medium", "url": "https://leetcode.com/problems/unique-paths-ii/", "tags": ["follow-up"]},
            {"id": 322, "title": "Coin Change", "difficulty": "Medium", "url": "https://leetcode.com/problems/coin-change/"},
            {"id": 518, "title": "Coin Change II", "difficulty": "Medium", "url": "https://leetcode.com/problems/coin-change-ii/", "tags": ["follow-up"]},
            {"id": 300, "title": "Longest Increasing Subsequence", "difficulty": "Medium", "url": "https://leetcode.com/problems/longest-increasing-subsequence/"},
            {"id": 1143, "title": "Longest Common Subsequence", "difficulty": "Medium", "url": "https://leetcode.com/problems/longest-common-subsequence/"},
            {"id": 5, "title": "Longest Palindromic Substring", "difficulty": "Medium", "url": "https://leetcode.com/problems/longest-palindromic-substring/"},
            {"id": 139, "title": "Word Break", "difficulty": "Medium", "url": "https://leetcode.com/problems/word-break/"},
            {"id": 416, "title": "Partition Equal Subset Sum", "difficulty": "Medium", "url": "https://leetcode.com/problems/partition-equal-subset-sum/"},
            {"id": 72, "title": "Edit Distance", "difficulty": "Hard", "url": "https://leetcode.com/problems/edit-distance/"},
            {"id": 10, "title": "Regular Expression Matching", "difficulty": "Hard", "url": "https://leetcode.com/problems/regular-expression-matching/"},
            {"id": 32, "title": "Longest Valid Parentheses", "difficulty": "Hard", "url": "https://leetcode.com/problems/longest-valid-parentheses/"},
        ],
        "spare": [
            {"id": 53, "title": "Maximum Subarray", "difficulty": "Medium", "url": "https://leetcode.com/problems/maximum-subarray/"},
            {"id": 152, "title": "Maximum Product Subarray", "difficulty": "Medium", "url": "https://leetcode.com/problems/maximum-product-subarray/"},
        ]
    }
]
