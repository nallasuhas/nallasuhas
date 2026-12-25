# I'm Suhas. I build software that knows when to say no.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/game-of-life-dark.gif">
  <img alt="Conway's Game of Life starting from the name SUHAS" src="assets/game-of-life-light.gif" width="100%">
</picture>

## Three things that refuse

**[ProofQR](https://github.com/nallasuhas/proofqr)** lets you prove one fact from a signed ID, such as "over 18", and nothing else. A cinema can check your age. If it also asks for your name, the wallet refuses:

<img src="assets/proofqr-refusal.png" width="600" alt="ProofQR's 'Try to cheat' panel. The cinema asks for too much and is rejected: wallet refused, shop has no permission to ask for name, date_of_birth">

**[GitGuard](https://github.com/nallasuhas/gitguard)** lets a local LLM run git for you, one command at a time. `git status` just runs. `git reset --hard` stops and shows which commits and uncommitted changes you would lose. That check is code, not a prompt, so the model can't talk its way past it.

**[AU Saathi](https://github.com/nallasuhas/au-saathi)** answers banking questions in English, Hindi and Hinglish from a bank's public pages. If a rate or fee isn't in the page it cites, the figure is removed and you get the source link instead. It's a hackathon prototype built with three teammates, not an official bank service. [Watch the demo](https://youtu.be/kYv-WkcQsDE).

## The number I'd rather not lead with

AU Saathi did the right thing on **93%** of the 122 questions we developed against. On 31 hidden questions we never tuned on, it was **87%**. The second number is the one to trust, and [every miss is written up](https://github.com/nallasuhas/au-saathi/blob/main/docs/evaluation.md).

## Also

- **[RescueOpt](https://github.com/nallasuhas/RescueOpt)** reads drone images taken after a disaster and suggests where to put relief facilities. [Read the report](https://github.com/nallasuhas/RescueOpt/blob/main/IEEE_Conference_Report.md).
- **[pixels-physics](https://nallasuhas.github.io/pixels-physics/)** is a particle sketch that scatters around your cursor.

<sub>The animation at the top is Conway's Game of Life, starting from my name. [Here's the script](scripts/game_of_life.py).</sub>
