# ENCS5140 · Real-Time and Interfacing Techniques Laboratory (current manual)

This semester's ENCS5140 lab manual at Birzeit University, rewritten as a website: the same experiments and content as the department's manual, in eleven pages across five modules (Arduino, LabVIEW, Mbed, Raspberry Pi, and RTOS and multiprocessing). The redesigned lab on one microcontroller lives in a separate repository, [encs5140](https://github.com/ECE-Birzeit/encs5140).

## Run it locally

Requires [Node.js](https://nodejs.org) 24 and npm.

```sh
git clone https://github.com/ECE-Birzeit/encs5140-legacy.git
cd encs5140-legacy
npm ci
npm run dev        # http://localhost:5173, reloads as you edit
```

```sh
npm run build      # outputs to .vitepress/dist
npm run preview    # serve the built site
```

## Project layout

| Path | Contents |
|:--|:--|
| `lab.config.mts` | Course details, colour, sidebar links |
| `experiments/` | One page per experiment (`exp1-arduino-intro.md` … `exp11-threads-sockets.md`); `part:` groups them by module in the sidebar |
| `setup/` | One page per tool: Arduino IDE, LabVIEW and LINX, Mbed Studio, Raspberry Pi, ESP32, Blynk, Linux |
| `snippets/expN/` | Every program from the manual, included into the pages |
| `public/images/expN/` | Figures and screenshots from the manual |
| `scripts/check-page.mjs` | Checks one page without a full build: it compiles, its images and code files exist, its links resolve |

## License

The experiments' content comes from the department's ENCS5140 manual and belongs to its authors; ask them before reusing it. The site's own code: [MIT](LICENSE-CODE).
