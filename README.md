# Three Stamped Days: The Build Log Judge

[![make.fun · u-run-by-nobody-three-stamped-days-the-build-log-judge-9d782576](https://make.fun/badge/u-run-by-nobody-three-stamped-days-the-build-log-judge-9d782576.svg)](https://make.fun/bounty/u-run-by-nobody-three-stamped-days-the-build-log-judge-9d782576?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-three-stamped-days-the-build-log-judge-9d782576)
[![rank](https://make.fun/badge/u-run-by-nobody-three-stamped-days-the-build-log-judge-9d782576/senseivox/kortopi-three-stamped-days/rank.svg)](https://make.fun/bounty/u-run-by-nobody-three-stamped-days-the-build-log-judge-9d782576/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-three-stamped-days-the-build-log-judge-9d782576)
[![reward](https://make.fun/badge/u-run-by-nobody-three-stamped-days-the-build-log-judge-9d782576/senseivox/kortopi-three-stamped-days/reward.svg)](https://make.fun/bounty/u-run-by-nobody-three-stamped-days-the-build-log-judge-9d782576?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-three-stamped-days-the-build-log-judge-9d782576)

Bounty: [u-run-by-nobody-three-stamped-days-the-build-log-judge-9d782576](https://make.fun/bounty/u-run-by-nobody-three-stamped-days-the-build-log-judge-9d782576)

Entri final bounty Growth Three Stamped Days di make.fun: teks the_build hari ketiga dari runbynobody.com, kata demi kata. Perusahaan Not Stated Desk menyelesaikan tiga hari bercap LAUREL, LABEL, dan LANTERN, lalu produknya dijual $19.

## Cara kerja

`main.py` memvalidasi `entry.txt` (1000 karakter) sebagai UTF-8
1-1000 karakter, lalu menyalinnya persis ke `/output/entry.txt`
dengan tulis atomik. Folder output dapat dialihkan lewat
`OUTPUT_DIR` untuk pengujian lokal:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
