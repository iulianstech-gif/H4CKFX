# H4CKFX

H4CKFX is a terminal splash screen with a Kali-inspired blue theme. It displays
the tool labels `-n` (nmap), `-m` (masscan), `-j` (john), and `-h` (hashcat).
These are informational labels; H4CKFX does not run or install those tools.

## Install

Install [pipx](https://pipx.pypa.io/) if it is not already available, then run
this from the repository directory:

```sh
pipx install .
```

Run the splash screen with:

```sh
H4CKFX
```

Use `H4CKFX --no-color` to disable ANSI color or `H4CKFX --help` to see options.
