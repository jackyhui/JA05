# Lesson 10 — Where apps get their data

18 December 2026.

Open the MTR app and it tells you the next train is 2 minutes away. The app
does not know that. It **asked** somebody, a second ago.

Today you ask the same question yourself, and print the answer.

## What you need

Thonny, and the internet. No board, no wiring.

## First: add one tool to Thonny

Python needs a helper called **requests** to ask a website for data. You
install it once, through Thonny's own menus. No administrator password.

1. Open Thonny
2. Menu: **Tools → Manage packages…**
3. Type `requests` in the search box
4. Click **Search on PyPI**
5. Click **requests** in the results, then **Install**
6. Wait for it to finish, then close the window

To check it worked, run `step1_fetch.py`. If you see
`ModuleNotFoundError: No module named 'requests'`, the install did not
finish — ask for help rather than trying again and again.

*If it will not install at all* (the school network sometimes blocks it),
use `hk.py` instead. The comments at the top of that file say what to
change.

## The Explorer

**[Open Data Explorer](https://sites.google.com/carmelss.edu.hk/dataexplorer/full-page-embed)**

Pick MTR, KMB or HKO, press Fetch, and click any value. It shows you the
path to that value and writes the Python for you. Use it whenever you are
not sure what a field is called.

## The steps

| Step | File | What you do |
|---|---|---|
| 1 | `step1_fetch.py` | Run it. Look at everything the MTR knows |
| 2 | `step2_one_field.py` | Pull out one number |
| 3 | `step3_board.py` | **Change LINE and STATION to your own** |

`hk.py` is only a spare, for anyone who could not install requests.

## The one idea

A web address is a **question**. The answer comes back as **JSON**: boxes
inside boxes.

```
data                              the whole answer
data["data"]                      the part about stations
data["data"]["TKL-TIK"]           this line, this station
data["data"]["TKL-TIK"]["UP"]     trains one direction — a LIST
data["data"]["TKL-TIK"]["UP"][0]  the FIRST train
...["ttnt"]                       minutes until it arrives
```

Each `[" "]` opens one more box. `[0]` takes the first thing in a list.

## Station codes

Three letters. `TIK` is Tiu Keng Leng, `CEN` is Central, `TUC` is Tung
Chung. The Explorer's Line menu shows every code with its real name.

Lines: `TKL` `KTL` `ISL` `TWL` `TCL` `AEL` `SIL` `EAL` `TML` `DRL`

## When it goes wrong

| What you see | What it means |
|---|---|
| `No module named 'requests'` | The install did not finish — see the top of this page |
| `The contents are empty!` | Wrong station code for that line |
| `KeyError: 'UP'` | That station has no trains in that direction right now |
| `urlopen error` | No internet, or the Wi-Fi dropped |
| `IndexError: list index out of range` | You asked for `[3]` and there are only 2 trains |

## Where to look things up

- MTR: [dataset page and spec](https://data.gov.hk/en-data/dataset/mtr-data2-nexttrain-data)
- KMB: [specification PDF](https://data.etabus.gov.hk/datagovhk/kmb_eta_api_specification.pdf)
- HKO: [documentation PDF](https://data.weather.gov.hk/weatherAPI/doc/HKO_Open_Data_API_Documentation.pdf)
- Everything Hong Kong publishes: [data.gov.hk](https://data.gov.hk/en/)

Looking things up is normal. Everybody does it.

## Next time

The same JSON, fetched by the ESP32 over Wi-Fi, shown on the LCD. The
Explorer already shows you that version — press **MicroPython**.
