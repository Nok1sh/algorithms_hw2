def task1():
    tests = {
        "Задание 1": [
            {"input": [[5, 7], [15, 12, 5, 13, 6]], "expected": 6},
            {"input": [[3, 1], [10, 20, 5]], "expected": 20},
            {"input": [[2, 15], [10, 5]], "expected": 1},
            {"input": [[2, 16], [10, 5]], "expected": 0},
            {"input": [[5, 5], [1, 1, 1, 1, 1]], "expected": 1},
            {"input": [[5, 6], [1, 1, 1, 1, 1]], "expected": 0},
            {"input": [[1, 1], [1]], "expected": 1},
            {"input": [[1, 2], [1]], "expected": 0}
        ]
    }
    solution = {
        "Задание 1": None
    }
    return "Задание 1", solution, tests


def task4():
    tests = {
        "Задание 4": [
            {"input": [5, ["A", "AB", "B", "AA", "ABC"]], "expected": ["AA", "AB"]},
            {"input": [10, ["ABC", "DEFG", "AB", "ABCAB", "DEFGA", "FG", "ABFG", "ABCAFG", "FGFG", "ABABC"]], "expected": ["ABCAB", "ABFG", "FGFG"]},
            {"input": [4, ["A", "B", "C", "AB"]], "expected": ["AB"]},
            {"input": [4, ["A", "B", "C", "D"]], "expected": []},
            {"input": [3, ["A", "AA", "AAA"]], "expected": ["AA", "AAA"]},
            {"input": [4, ["A", "A", "B", "AB"]], "expected": ["AB"]},
            {"input": [4, ["A", "B", "C", "BB"]], "expected": ["BB"]},
            {"input": [1000, ["A"] * 998 + ["AA", "AB"]], "expected": ["AA"]},
            {"input": [4, ["", "A", "B", "AB"]], "expected": ["AB"]},
            {"input": [4, ["X", "Y", "Z", "XYZ"]], "expected": []}
        ]
    }
    solution = {
        "Задание 4": None
    }
    return "Задание 4", solution, tests


def task7():
    tests = {
        "Задание 7": [
            {
                "input": [10, 8, [1, 7, 15, 8, 9, 15, 15, 19, 5, 19, "1 1 10", "1 1 3", "2 2 29", "1 1 3", "2 4 16", "1 2 5", "2 5 10", "1 2 5"]],
                "expected": [93, 39, 51, 87, 70]
            },
            {"input": [5, 3, [1, 2, 3, 4, 5, "1 1 3", "2 2 10", "1 1 3"]], "expected": [6, 14]},
            {"input": [3, 4, [10, 20, 30, "1 1 3", "2 2 5", "1 1 3", "1 2 2"]], "expected": [60, 45, 5]},
            {"input": [1, 2, [100, "1 1 1", "2 1 200", "1 1 1"]], "expected": [100, 200]},
            {"input": [2, 3, [5, 7, "1 1 2", "2 1 3", "1 1 2"]], "expected": [12, 10]},
            {"input": [4, 5, [1, 1, 1, 1, "1 1 4", "2 3 5", "1 2 3", "2 1 10", "1 1 4"]], "expected": [4, 6, 17]},
            {"input": [1, 1, [42, "1 1 1"]], "expected": [42]},
            {"input": [2, 1, [0, 0, "1 1 2"]], "expected": [0]},
            {"input": [3, 2, [1, 2, 3, "1 2 1", "1 3 3"]], "expected": [0, 3]},
            {"input": [10, 1, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, "1 1 10"]], "expected": [55]}
        ]
    }
    solution = {
        "Задание 7": None
    }
    return "Задание 7", solution, tests


def task11():
    tests = {
        "Задание 11": [
            {"input": [5, 15, [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 8, 7, 9, 3]], "expected": 9},
            {"input": [3, 10, [1, 2, 3, 4, 1, 2, 3, 4, 1, 2]], "expected": 6},
            {"input": [1, 5, [1, 2, 3, 4, 5]], "expected": 5},
            {"input": [10, 5, [1, 2, 3, 4, 5]], "expected": 5},
            {"input": [5, 5, [1, 1, 1, 1, 1]], "expected": 1},
            {"input": [2, 6, [1, 2, 3, 1, 2, 3]], "expected": 4},
            {"input": [3, 7, [1, 2, 3, 4, 5, 6, 7]], "expected": 7},
            {"input": [4, 8, [1, 2, 3, 4, 1, 2, 3, 4]], "expected": 4},
            {"input": [2, 8, [1, 2, 3, 4, 3, 4, 1, 2]], "expected": 6},
            {"input": [1, 1, [1]], "expected": 1}
        ]
    }
    solution = {
        "Задание 11": None
    }
    return "Задание 11", solution, tests


def task13():
    tests = {
        "Задание 13": [
            {
                "input": [10, [
                    "ADD JW SJXO",
                    "ADD RZBR YMW",
                    "ADD ADX LVT",
                    "ADD LKFLG UWM",
                    "PRINT ADX",
                    "UPDATE HNTP JQPVG",
                    "PRINT QURWB",
                    "DELETE MB"
                ]],
                "expected": ["ADX LVT", "ERROR", "ERROR", "ERROR"]
            },
            {
                "input": [15, [
                    "ADD RWJSN JFTF",
                    "ADD ZDH GOON",
                    "ADD FCDS TCAY",
                    "ADD FCDS TCAY",
                    "ADD HMGVI BWK",
                    "ADD JTDU TLWWN",
                    "ADD IXRJ ERF",
                    "ADD IAOD GRDO",
                    "PRINT IXRJ",
                    "PRINT JTDU",
                    "PRINT IXRJ",
                    "UPDATE ZDH IOX",
                    "PRINT ZDH",
                    "ADD GVWU RTA",
                    "DELETE ZDH"
                ]],
                "expected": ["IXRJ ERF", "JTDU TLWWN", "IXRJ ERF", "ZDH IOX"]
            },
            {
                "input": [8, [
                    "ADD A B",
                    "ADD A C",
                    "PRINT A",
                    "UPDATE A D",
                    "PRINT A",
                    "DELETE A",
                    "PRINT A",
                    "DELETE A"
                ]],
                "expected": ["A B", "A D", "ERROR", "ERROR"]
            },
            {
                "input": [4, [
                    "ADD K V",
                    "PRINT K",
                    "DELETE K",
                    "PRINT K"
                ]],
                "expected": ["K V", "ERROR"]
            },
            {
                "input": [6, [
                    "ADD X Y",
                    "ADD X Z",
                    "UPDATE X W",
                    "PRINT X",
                    "DELETE X",
                    "PRINT X"
                ]],
                "expected": ["ERROR", "X W", "ERROR"]
            },
            {
                "input": [2, [
                    "PRINT NOTEXIST",
                    "DELETE NOTEXIST"
                ]],
                "expected": ["ERROR", "ERROR"]
            },
            {
                "input": [1, [
                    "ADD KEY VALUE"
                ]],
                "expected": []
            },
            {
                "input": [3, [
                    "ADD A B",
                    "ADD A C",
                    "ADD B C"
                ]],
                "expected": ["ERROR"]
            }
        ]
    }
    solution = {
        "Задание 13": None
    }
    return "Задание 13", solution, tests


def task16():
    tests = {
        "Задание 16": [
            {
                "input": [
                    ["0 0", "2 -2", "5 1"],
                    3,
                    3.0
                ],
                "expected": [[0, 2], [1, 2], [2, 1]]
            },
            {
                "input": [
                    [
                        "3.168070 1.752490",
                        "0.500730 6.436580",
                        "0.089300 0.112720",
                        "2.275440 7.508780",
                        "0.779230 4.377090",
                        "0.644400 1.381650",
                        "1.844920 1.430420",
                        "8.079870 5.225030",
                        "7.823270 5.317290",
                        "1.788400 5.426120"
                    ],
                    10,
                    3.0
                ],
                "expected": [[5, 4], [1, 3], [4, 3], [6, 3], [9, 3], [0, 2], [2, 2], [3, 2], [7, 1], [8, 1]]
            },
            {
                "input": [
                    ["0 0", "1 0", "2 0", "3 0"],
                    4,
                    1.0
                ],
                "expected": [[0, 2], [1, 3], [2, 3], [3, 2]]
            },
            {
                "input": [
                    ["0 0", "1 0", "2 0", "3 0"],
                    4,
                    0.5
                ],
                "expected": [[0, 1], [1, 1], [2, 1], [3, 1]]
            },
            {
                "input": [
                    ["0 0", "0 0", "0 0"],
                    3,
                    0.0
                ],
                "expected": [[0, 3], [1, 3], [2, 3]]
            },
            {
                "input": [
                    ["0 0", "1 1", "2 2"],
                    3,
                    1.5
                ],
                "expected": [[0, 2], [1, 3], [2, 2]]
            },
            {
                "input": [
                    ["0 0", "10 10", "20 20"],
                    3,
                    1.0
                ],
                "expected": [[0, 1], [1, 1], [2, 1]]
            },
            {
                "input": [
                    ["0 0", "0 1", "0 2", "0 3", "0 4"],
                    5,
                    1.0
                ],
                "expected": [[0, 2], [1, 3], [2, 3], [3, 3], [4, 2]]
            },
            {
                "input": [
                    ["0 0"],
                    1,
                    1.0
                ],
                "expected": [[0, 1]]
            },
            {
                "input": [
                    ["0 0", "1 0", "2 0", "3 0", "4 0", "5 0", "6 0", "7 0", "8 0", "9 0"],
                    10,
                    2.0
                ],
                "expected": [[0, 3], [1, 4], [2, 5], [3, 5], [4, 5], [5, 5], [6, 5], [7, 5], [8, 4], [9, 3]]
            }
        ]
    }
    solution = {
        "Задание 16": None
    }
    return "Задание 16", solution, tests


def task19():
    tests = {
        "Задание 19": [
            {"input": ["abcd", "abcbbcbd", 4, 8], "expected": 1},
            {"input": ["aaa", "aaaaa", 3, 5], "expected": 5},
            {"input": ["abbababacaab", "abbababababacaab", 12, 16], "expected": 8},
            {"input": ["a", "a", 1, 1], "expected": 1},
            {"input": ["", "", 0, 0], "expected": 1},
            {"input": ["a", "aa", 1, 2], "expected": 2},
            {"input": ["ab", "abab", 2, 4], "expected": 2},
            {"input": ["abc", "abc", 3, 3], "expected": 4},
            {"input": ["x", "xy", 1, 2], "expected": 0},
            {"input": ["aa", "aaa", 2, 3], "expected": 3}
        ]
    }
    solution = {
        "Задание 19": None
    }
    return "Задание 19", solution, tests


def task23():
    tests = {
        "Задание 23": [
            {"input": ["examwillpasstheexam", ["will", "pass", "the", "exam", "i"]], "expected": "YES"},
            {"input": ["abacaba", ["abac", "caba"]], "expected": "NO"},
            {"input": ["abacaba", ["abac", "caba", "aba"]], "expected": "YES"},
            {"input": ["", ["a", "b"]], "expected": "YES"},
            {"input": ["a", ["a"]], "expected": "YES"},
            {"input": ["a", ["b"]], "expected": "NO"},
            {"input": ["abc", ["a", "b", "c"]], "expected": "YES"},
            {"input": ["abc", ["ab", "bc"]], "expected": "YES"},
            {"input": ["abc", ["a", "bc"]], "expected": "YES"},
            {"input": ["abc", ["ab", "c"]], "expected": "YES"}
        ]
    }
    solution = {
        "Задание 23": None
    }
    return "Задание 23", solution, tests


def task26():
    tests = {
        "Задание 26": [
            {"input": ["No"], "expected": "NoN"},
            {"input": ["OnLine"], "expected": "OnLineiLnO"},
            {"input": ["AbabaAab"], "expected": "AbabaAabAba"},
            {"input": ["a"], "expected": "aa"},
            {"input": ["ab"], "expected": "abba"},
            {"input": ["abc"], "expected": "abcba"},
            {"input": ["racecar"], "expected": "racecar"},
            {"input": ["hello"], "expected": "helloolleh"},
            {"input": ["world"], "expected": "worldlrow"},
            {"input": ["madam"], "expected": "madam"}
        ]
    }
    solution = {
        "Задание 26": None
    }
    return "Задание 26", solution, tests


def task28():
    tests = {
        "Задание 28": [
            {"input": ["aaba"], "expected": 8},
            {"input": ["abc"], "expected": 6},
            {"input": ["aaaa"], "expected": 4},
            {"input": ["a"], "expected": 1},
            {"input": ["ab"], "expected": 3},
            {"input": ["abcdef"], "expected": 21},
            {"input": ["abab"], "expected": 7},
            {"input": ["abcabc"], "expected": 15},
            {"input": ["aaaaaaaaaa"], "expected": 10},
            {"input": ["abcdefghijklmnopqrstuvwxyz"], "expected": 351}
        ]
    }
    solution = {
        "Задание 28": None
    }
    return "Задание 28", solution, tests