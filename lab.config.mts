// Everything about this lab in one place. Edit this file, then write pages in experiments/ and setup/:
// the sidebar, the Experiment Navigator, the home page, link previews, the favicon and app icons all
// follow from it. See README.md.
import type { DefaultTheme } from 'vitepress'

type Link = DefaultTheme.SidebarItem

export default {
  // Course code and name, as they appear on Ritaj
  code: 'ENCS5140',
  name: 'Real-Time and Interfacing Techniques Laboratory',

  // Where the site lives: encsXXXX.birzeit.me (ask the birzeit.me admin to point the subdomain here),
  // and the GitHub repository, for "Edit this page" links
  host: 'encs5140.birzeit.me',
  repo: 'ECE-Birzeit/encs5140-legacy',   // becomes ECE-Birzeit/encs5140 once the repos swap names

  // Shown on link previews and the home page: the boards, tools or languages the lab uses
  platform: 'Arduino · LabVIEW · Mbed · Raspberry Pi · ESP32 · Linux',

  // The lab's colour: a darker shade for the light theme, a lighter one for the dark theme.
  // Taken: red 4110, blue 4101, orange 5150, teal 5101. ENCS5140 is green, a scope trace's colour.
  accent: { light: '#15803d', dark: '#4ade80' },

  // The pinout panel: one tab per board, drawings in public/images/pinout/ (scripts/draw-pinout-*.py)
  pinout: {
    boards: [
      { key: 'uno', label: 'Arduino Uno' },
      { key: 'mbed', label: 'mbed LPC1768' },
      { key: 'raspberry-pi', label: 'Raspberry Pi' },
      { key: 'esp32', label: 'ESP32 DevKit' },
    ],
    width: 2200,
  } as null | { boards: { key: string; label: string }[]; width: number },

  // The department's manual as a PDF in public/, or null when there isn't one
  manual: null as string | null,

  // Google Analytics: every lab on birzeit.me reports to the same property, so birzeit.me's
  // dashboard counts it. Leave as is.
  analytics: 'G-K834Q72PP9',

  // Three short cards on the home page
  features: [
    { title: 'This semester\'s manual', details: 'The current ENCS5140 experiments, rewritten step by step: Arduino, LabVIEW, Mbed, Raspberry Pi, FreeRTOS on the ESP32, and Linux processes and threads.' },
    { title: 'Code you can copy', details: 'Every program from the manual as a clean listing with a copy button, ready to paste into the Arduino IDE, Mbed Studio or a Linux terminal.' },
    { title: 'Works offline', details: 'Install the site from the browser menu and every page, image and code listing opens without internet.' },
  ],

  // Experiments that aren't written yet, listed (without a link) in the Experiment Navigator
  planned: [] as { n: number; title: string; topics: string }[],

  // Sidebar, bottom: tools to install and the manual
  downloads: [
    { text: 'Arduino IDE', link: 'https://www.arduino.cc/en/software' },
    { text: 'LabVIEW Community Edition', link: 'https://www.ni.com/en/support/downloads/software-products/download.labview.html' },
    { text: 'Mbed Studio', link: 'https://github.com/ARMmbed/mbed-studio' },
    { text: 'Raspberry Pi Imager', link: 'https://www.raspberrypi.com/software/' },
  ] as Link[],

  // Sidebar, bottom: datasheets and reference manuals
  docs: [
    { text: 'Arduino language reference', link: 'https://docs.arduino.cc/language-reference/' },
    { text: 'ESP32 Arduino core documentation', link: 'https://docs.espressif.com/projects/arduino-esp32/en/latest/' },
    { text: 'Mastering the FreeRTOS Kernel (free book)', link: 'https://www.freertos.org/Documentation/02-Kernel/07-Books-and-manual/01-RTOS_book' },
  ] as Link[],
}
