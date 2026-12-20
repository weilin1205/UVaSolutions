# C/C++ Solutions for UVa Problems

My C/C++ solutions to [UVa Online Judge](https://onlinejudge.org/) problems, written since June 2022 while preparing for the CPE (Collegiate Programming Examination). Most of them are on the CPE one-star list.

這裡是我從 2022 年 6 月開始準備 CPE 時寫下的 UVa 題解，大多是 CPE 一顆星題目。

## 📖 Explanations on my blog

Step-by-step write-ups, in Traditional Chinese, are on [Weilin's Blog](https://weilin1205.github.io/):

- [CPE必考一顆星選集49題全詳解](https://weilin1205.github.io/2022/07/28/UVa/CPEbasic/): all 49 one-star CPE problems, solved and explained
- [程式解題通用技巧總整理](https://weilin1205.github.io/posts/uva-exam-tips/): input handling, data structures, algorithms and other techniques for UVa and coding interviews

If these solutions help you, a ⭐ on this repository is appreciated.

## 📁 Layout

| Path | Contents |
| --- | --- |
| `volumeNNN/` | One solution per problem, named `uva<number>_<title>.cpp`; problem 10041 is in `volume100/` |
| `UVaTestData/volNNN/` | Test input and expected output, `<number>.in` and `<number>.out`, mostly collected from [uDebug](https://www.udebug.com/) |

## 🧪 Testing a solution

Run a solution against the test data before submitting it to the judge:

```bash
g++ -std=c++17 -O2 volume100/uva10041_Vitos_Family.cpp -o sol
./sol < UVaTestData/vol100/10041.in > my.out
diff --strip-trailing-cr my.out UVaTestData/vol100/10041.out && echo "Matches the test data"
```
