<img src="./assets/helios.svg" width="100%" alt="HELIOS · Suraj Chaudhari · Reverse engineering the engineer">

<p align="center">
<a href="https://surajchaudhari.vercel.app/"><img src="./assets/portfolio.svg" width="27%" alt="Portfolio"></a>
<a href="https://www.linkedin.com/in/suraj-chaudhari-90444b235/"><img src="./assets/linkedin.svg" width="27%" alt="LinkedIn"></a>
<a href="mailto:surajchaudhari1913@gmail.com"><img src="./assets/email.svg" width="27%" alt="Email Suraj"></a>
</p>

<p align="center"><strong>Malware analysis &nbsp;·&nbsp; Reverse engineering &nbsp;·&nbsp; Cybersecurity research</strong></p>

<img src="./assets/boot.svg" width="100%" alt="01 · HELIOS OS system boot · whoami returns Suraj Chaudhari, malware analyst. Projects include security, AI, hardware and games.">

<details>
<summary><code>suraj@helios:~$ ls projects/</code> &nbsp; Open the project directory</summary>

- [security/OpenHomeSIEM](https://github.com/iamHelios04/OpenHomeSIEM)
- [security/Static-Malware-Analyzer](https://github.com/iamHelios04/STATIC-MALWARE-ANALYSIS-AUTOMATED-REPORT-GENERATION-SYSTEM-WITH-AI)
- [ai/Education-Agent · Loan-Prediction](https://surajchaudhari.vercel.app/#projects)
- [hardware/Bluetooth-Home](https://surajchaudhari.vercel.app/#projects)
- [games/BoomerangBrawl](https://github.com/iamHelios04/BoomerangBrawl)
- [hidden/.case-04](./case/01.md)

</details>

## <img src="./assets/n2.svg" width="38" alt="02"> Analyzing suraj.exe

<img src="./assets/decode.svg" width="100%" alt="Hexadecimal bytes reveal SURAJ CHAUDHARI">

I'm **Suraj Girish Chaudhari**, a malware analyst from **Surat, India**. I like to take a Windows program apart, predict what it will do from its imports and strings, then watch what actually happens to the machine.

That curiosity follows me home. I built a dashboard for my router logs, wired up a temperature-controlled fan, and turned two phones into arcade controllers.

🎓 **B.E. in Computer Engineering** · C.K. Pithawala College of Engineering and Technology, Surat · 2022–2026<br>
Minor in Data Science and Machine Learning · CGPA 7.95/10

<details>
<summary><code>$ strings suraj.exe</code> &nbsp; Read the file metadata</summary>

```text
  _   _  _____  _      ___   ___   ____
 | | | || ____|| |    |_ _| / _ \ / ___|
 | |_| ||  _|  | |     | | | | | |\___ \
 |  _  || |___ | |___  | | | |_| | ___) |
 |_| |_||_____||_____||___| \___/ |____/

 FILE       suraj.exe         ALIAS     HELIOS
 TYPE       Human             ID        HLS-004
 TARGETS    Windows · Linux   ARCH      x86 / x64
 LANGUAGES  English · Hindi · Marathi · Gujarati
 .rodata    53 55 4e
```

</details>

## <img src="./assets/n3.svg" width="38" alt="03"> Import table

<p>
<img height="29" src="./assets/tag-defense.svg" alt="Detection">
<img height="29" src="./assets/tag-binary-tools.svg" alt="Reverse engineering">
<img height="29" src="./assets/tag-systems.svg" alt="Systems">
<img height="29" src="./assets/tag-models.svg" alt="AI and ML">
<img height="29" src="./assets/tag-infra.svg" alt="Cloud">
<img height="29" src="./assets/tag-hardware.svg" alt="Hardware">
</p>

| Module | What I work with |
| --- | --- |
| 🟢 Detection | EDR agents, indicators of compromise, SIEM rules, digital forensics |
| 🔵 Binary analysis | Windows PE files, static and dynamic analysis, registry and process activity |
| 🟣 Systems | Windows and Linux internals, x86/x64, eBPF, Kali, Ubuntu, CentOS, macOS |
| 🟠 Networking | TCP/IP, DNS, HTTP, TLS, SSH, Wireshark, Scapy, Nmap, Burp Suite, Metasploit |
| 🧠 AI and data | LLMs, RAG, LangChain, LlamaIndex, PyTorch, pandas, NumPy, Matplotlib, Power BI |
| 🟡 Cloud and DevOps | AWS, Oracle Cloud, IAM, VPCs, load balancers, Terraform, Docker, Git |
| 🔴 Code and hardware | Python, Rust, C, Arduino, Bluetooth Low Energy |

## <img src="./assets/n4.svg" width="38" alt="04"> Execution timeline

**🟠 Jan–Sep 2026 &nbsp; / &nbsp; Malware Analyst · Reverse Engineering**<br>
**Zeronsec India** · Vadodara<br>
I compared PE headers, strings and imports with process, network and registry activity during controlled execution. I documented hashes, domains and IPs, worked with EDR agents and explored eBPF for Linux monitoring.

**🟣 Aug–Sep 2025 &nbsp; / &nbsp; Vulnerability Assessment and Penetration Testing Intern**<br>
**Cybersecurity Umbrella** · Surat<br>
I assessed network and web application vulnerabilities in Kali Linux using Nmap, Wireshark, Burp Suite and Metasploit.

**🔵 Jul 2025 &nbsp; / &nbsp; Data Analytics and Machine Learning Intern**<br>
**Infolabz** · Ahmedabad<br>
I prepared data in Python, built machine learning workflows and visualized results in Power BI.

**🟢 Jun–Jul 2025 &nbsp; / &nbsp; Artificial Intelligence Intern**<br>
**IBM SkillsBuild**<br>
I developed an education assistant with Gemini and IBM tools for the UN's Quality Education goal.

**Additional training** · AI-CONSEC, ISEA (Jan 2026) · Advanced Threat Detection Bootcamp, ISEA at SVNIT Surat (Aug 2025)

## <img src="./assets/n5.svg" width="38" alt="05"> Extracted artifacts

<p align="center">
<a href="https://github.com/iamHelios04/OpenHomeSIEM"><img src="./assets/siem.svg" width="32%" alt="OpenHomeSIEM repository"></a>
<a href="https://github.com/iamHelios04/STATIC-MALWARE-ANALYSIS-AUTOMATED-REPORT-GENERATION-SYSTEM-WITH-AI"><img src="./assets/binary.svg" width="32%" alt="Static malware analysis repository"></a>
<a href="https://github.com/iamHelios04/BoomerangBrawl"><img src="./assets/brawl.svg" width="32%" alt="Boomerang Brawl repository"></a>
</p>

**[OpenHomeSIEM](https://github.com/iamHelios04/OpenHomeSIEM)** · My home network sends logs over UDP and TCP. I built a FastAPI collector, SQLite event store and searchable React dashboard that highlights unusual activity.

**[Static Malware Analyzer](https://github.com/iamHelios04/STATIC-MALWARE-ANALYSIS-AUTOMATED-REPORT-GENERATION-SYSTEM-WITH-AI)** · My Python tool checks file signatures and headers, extracts strings, looks up hashes on VirusTotal and combines AI-assisted classification with evidence in a report.

**[Boomerang Brawl](https://github.com/iamHelios04/BoomerangBrawl)** · A two-player arcade game with ricochets and timed catches. Scan a QR code to play with touch or motion controls on a phone.

<p align="center">
<a href="https://surajchaudhari.vercel.app/#projects"><img src="./assets/learn.svg" width="32%" alt="Education AI project in portfolio"></a>
<a href="https://surajchaudhari.vercel.app/#projects"><img src="./assets/loans.svg" width="32%" alt="Loan prediction project in portfolio"></a>
<a href="https://surajchaudhari.vercel.app/#projects"><img src="./assets/ble.svg" width="32%" alt="Bluetooth light and fan project in portfolio"></a>
</p>

**Education AI** · I used Flask and Gemini 1.5 Flash to build a learning assistant for the UN’s Sustainable Development Goal 4, Quality Education.

**Loan prediction** · I cleaned application data with pandas, trained a model to predict loan approvals and visualized the results in Power BI.

**Bluetooth light and fan** · A DHT11 temperature sensor controls fan speed. A phone can override it and switch the light over Bluetooth Low Energy.

**Two more security labs** · In my **threat detection lab** I traced events with Chainsaw and tested firewall rules. In my **vulnerability assessment lab** I mapped services and reviewed how they were exposed.

[Explore the project files in my portfolio →](https://surajchaudhari.vercel.app/#projects)

## <img src="./assets/n6.svg" width="38" alt="06"> Runtime telemetry

<a href="https://github.com/iamHelios04?tab=repositories"><img src="./assets/pulse.svg" width="100%" alt="Helios Racing car on a year of GitHub contributions, followed by my 28-day activity chart. Browse my repositories."></a>

[Watch the animated lap](https://raw.githubusercontent.com/iamHelios04/iamHelios04/main/assets/pulse.svg#race) · [Play Helios Racing](https://helios-racing.onrender.com/)

<details>
<summary><code>$ read eclipse.log</code> &nbsp; How do the lap and the rays work?</summary>

The red car races through my last 365 complete UTC days. Green squares mark active days. Brighter green means more contributions. The circuit changes as I code.

Start at twelve o'clock and move clockwise. Each ray represents one of the last 28 complete UTC days. Its length follows the day's contribution count on a logarithmic scale. The same 28 days power the bar chart above.

[Python renderer](./scripts/eclipse.py) · [Daily refresh history](https://github.com/iamHelios04/iamHelios04/actions/workflows/eclipse.yml)

</details>

## <img src="./assets/n7.svg" width="38" alt="07"> Research lab

<img src="./assets/lab.svg" width="100%" alt="My pixel lab with three screens, server lights, rain, coffee and a small robot">

These are the questions that keep me experimenting.

- **Malware and operating systems** · When a program runs, which details would I miss if I only read its imports?
- **Linux endpoint security** · Which eBPF events help distinguish an ordinary process from one worth investigating?
- **AI for defense** · Can a retrieval system point an analyst to the exact log entries behind each claim?
- **Cloud security** · How do IAM permissions and network rules interact when a service moves into a VPC?
- **Hardware and games** · How can I make a small movement of a phone feel like a convincing boomerang throw?

## <img src="./assets/n8.svg" width="38" alt="08"> Hidden challenge

<a href="./case/01.md"><img src="./assets/case.svg" width="100%" alt="Play The Silent Camera, a fictional two-step investigation"></a>

A camera drops offline. Six seconds later, someone signs in from its IP address. **[Follow the evidence and capture the flag →](./case/01.md)**

**Bonus flag** · Find three bytes in the file metadata. Decode them and put the answer inside `HELIOS{…}`.

<details>
<summary>Reveal a hint</summary>

Expand the `strings` command near the top. Read the three hexadecimal values in `.rodata` as uppercase ASCII letters.

</details>

<details>
<summary>Check the bonus flag</summary>

`HELIOS{SUN}` ☀️ &nbsp; The bytes `53 55 4E` spell `SUN`.

</details>

## <img src="./assets/n9.svg" width="38" alt="09"> Communication channels

If you're working on endpoint monitoring, malware analysis or an unusual game controller, I'd love to hear what you're building.

<p align="center">
<a href="https://surajchaudhari.vercel.app/"><img src="./assets/portfolio.svg" width="27%" alt="Portfolio"></a>
<a href="https://www.linkedin.com/in/suraj-chaudhari-90444b235/"><img src="./assets/linkedin.svg" width="27%" alt="LinkedIn"></a>
<a href="mailto:surajchaudhari1913@gmail.com"><img src="./assets/email.svg" width="27%" alt="Email Suraj"></a>
</p>

<p align="center"><code>End of analysis. Stay curious.</code> &nbsp; ☀️</p>
