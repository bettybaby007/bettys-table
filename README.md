# Betty's table

An AI-powered personal food journal for macOS & iPhone.

Turn a conversation about what you ate into a private, structured meal record. Use the same data feed for a Mac dashboard and an iPhone Scriptable widget.

## How it works

1. Send a meal description, photo, or nutrition label to ChatGPT.
2. The Betty's table skill records the food and portion, estimates energy and macronutrients, and checks for duplicate events.
3. With your authorization, ChatGPT writes a monthly JSON feed to **your own private GitHub repository**.
4. Your clients read that feed using repository-scoped, read-only credentials.

No separate model API key is required for the ChatGPT-mediated logging workflow. This project is a food diary, not a diet prescription or a medical tool.

## What's included

- [Skill instructions](skills/bettys-table/SKILL.md)
- [Data format and safe write protocol](skills/bettys-table/references/data-protocol.md)
- [Client architecture, setup and troubleshooting](skills/bettys-table/references/client-setup.md)
- [Local packet validator](skills/bettys-table/scripts/meal_packet.py)

**Release status:** This repository currently contains the reusable skill and client integration specification. The Mac application and iPhone widget installation packages are not yet included.

## Get started

1. Download the `skills/bettys-table` folder (or download this repository as a ZIP and extract that folder).
2. In ChatGPT, open Plugins → Skills → Add → Upload from your computer. Upload the skill folder or a ZIP containing its files, if supported.
3. Create a separate **private** GitHub repository for your food records. Connect the appropriate GitHub account to ChatGPT and authorize access to that repository only.
4. Follow the [setup guide](skills/bettys-table/references/client-setup.md) to configure the clients or rebuild them. Never use this public repository as a data store for meals.
5. Invoke the skill and ask it to record a meal, or use a dedicated meal-logging conversation.

Example: “Use $bettys-table to record my lunch: a sandwich and a latte. Please estimate the portions and sync the meal to my private repository.”

## Privacy by design

- Public project files are separate from private meal records.
- Never commit access tokens, private conversation links, personal photos, or health data.
- Store client credentials in macOS Keychain or Scriptable Keychain; use least privilege.
- Exact brand labels are preferred; generic estimates are clearly marked.
- Mac and iPhone update on their own schedules, so a successful cloud write does not imply instant device display.

## 中文简介

Betty's table 是一套连接 ChatGPT、GitHub 私有数据仓库与 Mac / iPhone 客户端的日常饮食记录工作流。用户只需发照片或文字，AI 完成营养估算、结构化记录与同步。公开仓库仅分享方法及代码，不保存个人饮食数据。

当前版本已开放 Skill、数据协议和客户端搭建规范，原生客户端安装包尚未发布。

## License

A reuse license has not yet been selected. Public visibility alone does not grant permission to redistribute or modify the project beyond applicable platform terms.
