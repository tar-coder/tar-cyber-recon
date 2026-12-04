# 🛡️ tar-cyber-recon

![Version](https://shields.io)
![License](https://shields.io)
![Platform](https://shields.io)
![Maintained](https://shields.io)

**`tar-cyber-recon`** သည် Cybersecurity သုတေသီများ၊ Penetration Tester များနှင့် Bug Bounty Hunter များအတွက် အထူးဖန်တီးထားသော မြန်ဆန်ပြီး အလိုအလျောက် အလုပ်လုပ်နိုင်သည့် Reconnaissance (သတင်းအချက်အလက် စုဆောင်းရေး) Tool တစ်ခုဖြစ်ပါသည်။ ကနဦး အချက်အလက်ရှာဖွေခြင်း (Information Gathering) လုပ်ငန်းစဉ်များကို တစ်နေရာတည်းတွင် လွယ်ကူချောမွေ့စွာ လုပ်ဆောင်နိုင်ရန် ပေါင်းစပ်ပေးထားပါသည်။

---

## ⚠️ ဥပဒေကြောင်းရာ သတိပေးချက် (Legal Disclaimer)
> **ပညာရေးနှင့် ခွင့်ပြုချက်ရ စမ်းသပ်စစ်ဆေးမှုများအတွက်သာ အသုံးပြုရန် ဖြစ်ပါသည်။**  
> ကြိုတင်ခွင့်ပြုချက် မရရှိဘဲ အခြားသူများ၏ စနစ်များကို တိုက်ခိုက်ရန် `tar-cyber-recon` အား အသုံးပြုခြင်းသည် တရားမဝင်ပါ။ သက်ဆိုင်ရာ ဒေသဆိုင်ရာ၊ ပြည်နယ်နှင့် နိုင်ငံတော်ဥပဒေများကို လိုက်နာရန်မှာ အသုံးပြုသူ၏ တာဝန်သာ ဖြစ်ပါသည်။ ဤပရိုဂရမ်ကို တလွဲအသုံးပြုခြင်း သို့မဟုတ် ၎င်းကြောင့် ဖြစ်ပေါ်လာသော ပျက်စီးဆုံးရှုံးမှုများအတွက် ရေးသားသူများတွင် လုံးဝတာဝန်မရှိပါ။

---

## ✨ အဓိက လုပ်ဆောင်ချက်များ (Features)
- 🔍 **Subdomain ရှာဖွေခြင်း (Subdomain Enumeration):** Passive နှင့် Active နည်းလမ်းများကို အသုံးပြု၍ Subdomain များကို လျင်မြန်စွာ ရှာဖွေပေးခြင်း။
- 🌐 **Live Host စစ်ဆေးခြင်း (Live Host Probing):** အလုပ်မလုပ်တော့သော Domain များကို ဖယ်ထုတ်ပြီး လက်ရှိအသုံးပြုနေသော Web Server များနှင့် HTTP Status Code များကို စစ်ဆေးပေးခြင်း။
- 🚪 **Port စစ်ဆေးခြင်း (Port Scanning):** ပွင့်နေသော Service များနှင့် ဝင်ရောက်နိုင်ခြေရှိသော အပေါက်များကို သိရှိရန် မြန်ဆန်စွာ Port Scan ဖတ်ပေးခြင်း။
- 📂 **Directory နှင့် ဖိုင်များ ရှာဖွေခြင်း (Directory & File Bruteforcing):** ဖုံးကွယ်ထားသော လမ်းကြောင်းများ (Hidden Paths)၊ Backup ဖိုင်များနှင့် အရေးကြီး Directory များကို ဖော်ထုတ်ပေးခြင်း။
- 🛠️ **နည်းပညာပိုင်း စစ်ဆေးခြင်း (Technology Detection):** အသုံးပြုထားသော Web Framework များ၊ CMS များ၊ Server Version များနှင့် WAF များကို ခွဲခြားသိရှိနိုင်ခြင်း။
- 📊 **သပ်ရပ်သော အစီရင်ခံစာ ထုတ်ပေးခြင်း (Clean Reporting):** ရှာဖွေတွေ့ရှိချက် အားလုံးကို ဖတ်ရှုရလွယ်ကူစေရန် သီးသန့် Output Directory တစ်ခုအတွင်း စနစ်တကျ သိမ်းဆည်းပေးခြင်း။

---

## 🚀 ထည့်သွင်းနည်း (Installation)

Repository ကို Clone လုပ်ပြီး လိုအပ်သော Dependency များ ထည့်သွင်းရန် အောက်ပါ Command များကို အဆင့်ဆင့် Run ပါ-

```bash
# Repository ကို Clone လုပ်ရန်
git clone https://github.com/tar-coder/tar-cyber-recon.git

# ဖိုင်လမ်းကြောင်းထဲသို့ ဝင်ရန်
cd tar-cyber-recon

# Run ခွင့် (Execution permissions) ပေးရန်
chmod +x install.sh tar-cyber-recon.sh

# လိုအပ်သည်များကို ထည့်သွင်းရန်
./install.sh
```

*(မှတ်ချက် - သင့်စက်ထဲတွင် `Go`၊ `Python3` နှင့် အခြေခံ Networking Tool များ ကြိုတင်ထည့်သွင်းထားရန် လိုအပ်ပါသည်။)*

---

## 💻 အသုံးပြုနည်း (Usage)

### အခြေခံ စစ်ဆေးခြင်း (Basic Reconnaissance)
Target Domain တစ်ခုကို သာမန် Scan ဖတ်ရန်-
```bash
./tar-cyber-recon.sh -d example.com
```

### အပြည့်အစုံ စစ်ဆေးခြင်း (Full Aggressive Scan)
Subdomain ရှာဖွေခြင်း၊ Port Scan ဖတ်ခြင်းနှင့် Directory ရှာဖွေခြင်းများကို တစ်ပြိုင်နက် လုပ်ဆောင်ရန်-
```bash
./tar-cyber-recon.sh -d example.com --full -o results/example
```

### အကူအညီ ကြည့်ရှုရန် (Help Menu)
အသုံးပြုနိုင်သော Flag နှင့် Option အားလုံးကို ကြည့်ရှုရန်-
```bash
./tar-cyber-recon.sh -h
```

| Flag | အသေးစိတ် ရှင်းလင်းချက် |
| :--- | :--- |
| `-d, --domain` | စစ်ဆေးလိုသော Target Domain အမည် (မဖြစ်မနေ ထည့်ရန်) |
| `-o, --output` | Scan ရလဒ်များ သိမ်းဆည်းမည့် Folder အမည် သတ်မှတ်ရန် |
| `-f, --full` | အသေးစိတ် အပြည့်အစုံ စစ်ဆေးမည့် စနစ်ကို ဖွင့်ရန် |
| `-t, --threads` | တစ်ပြိုင်နက် အလုပ်လုပ်မည့် Thread အရေအတွက် (ပုံမှန်: 20) |
| `-h, --help` | အကူအညီ စာမျက်နှာကို ပြသရန် |

---

## 📁 ရလဒ်ဖိုင်များ ဖွဲ့စည်းပုံ (Output Structure)

Scan ဖတ်ပြီးသွားပါက ရလဒ်များကို အောက်ပါအတိုင်း စနစ်တကျ ဖိုင်ခွဲ၍ သိမ်းဆည်းပေးပါမည်-

```text
results/://example.com
├── subdomains.txt       # ရှာဖွေတွေ့ရှိထားသော Subdomain အားလုံး
├── live_hosts.txt       # လက်ရှိ အလုပ်လုပ်နေသော HTTP/HTTPS URL များ
├── open_ports.txt       # Nmap/Port Scan ရလဒ်များ
├── directories.txt      # တွေ့ရှိထားသော Endpoint များနှင့် ဖုံးကွယ်ထားသော ဖိုင်များ
└── report.md            # စစ်ဆေးမှု အကျဉ်းချုပ် အစီရင်ခံစာ
```

---

## 🤝 ပူးပေါင်းပါဝင်ခြင်း (Contributing)

Tool ကို ပိုမိုကောင်းမွန်အောင် အကြံပြုခြင်း၊ Error များ သတင်းပို့ခြင်းနှင့် Feature အသစ်များ ပေါင်းထည့်ခြင်းတို့ကို အမြဲကြိုဆိုပါသည်!
1. Project ကို Fork လုပ်ပါ
2. Feature Branch အသစ်တစ်ခု ဖန်တီးပါ (`git checkout -b feature/AmazingFeature`)
3. ပြင်ဆင်ချက်များကို Commit လုပ်ပါ (`git commit -m 'Add some AmazingFeature'`)
4. Branch သို့ Push လုပ်ပါ (`git push origin feature/AmazingFeature`)
5. Pull Request တစ်ခု ဖွင့်ပါ

---

## 📝 လိုင်စင် (License)

MIT License အောက်တွင် ဖြန့်ဝေထားပါသည်။ အသေးစိတ် သိရှိလိုပါက `LICENSE` ဖိုင်တွင် ကြည့်ရှုနိုင်ပါသည်။

---
*Cybersecurity အသိုင်းအဝိုင်းအတွက် 💻 နှင့် ☕ တို့ဖြင့် ဖန်တီးထားပါသည်။*

### Screenshot

img width="1080" height="2340" alt="Screenshot_2026-12-04-14-13-30-053_com termux" src="https://github.com/user-attachments/assets/e4a6d076-5746-40af-8577-484c0d259f82" />

