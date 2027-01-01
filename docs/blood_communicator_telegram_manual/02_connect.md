# Connect and Disconnect

## Once: a Number for the Program

Telegram wants to know which program signs in. So you need an **api_id** and an **api_hash**. They are free.

1. Open [my.telegram.org](https://my.telegram.org) and sign in with your phone number.
2. Choose **API development tools** and fill in the form.
3. Keep both values as secrets of your Hero. Each command asks for the value and does not show it:

```bash
lab secrets set TELEGRAM_API_ID
lab secrets set TELEGRAM_API_HASH
```

## Connect an Account

Use your own number, with `+` and the country:

```bash
hcommunicator account telegram +32470000000
```

1. Telegram sends you a code. The command says where to look: mostly in the Telegram app on your phone.
2. Type the code. You have 15 minutes for this.
3. Does your account have a password too (two-step verification)? Then type it. It is not shown.

The first chats come in now. In the Telegram app, under **Settings**, **Devices**, you see a new device with the name **Hero**.

> Never give this code to somebody else. Who has it can sign in as you.

## See How It Goes

```bash
hcommunicator account list
```

It shows each account, and what is wrong with it. `must be connected again` means that the device was signed out. Connect again with the same command. Nothing comes in twice.

Telegram can ask your Hero to wait, when it asks too much. Your Hero then waits that long, and goes on by itself.

## Disconnect

```bash
hcommunicator account disconnect +32470000000
```

Your Hero signs out at Telegram and deletes its key. The chats stay on your Hero, but you cannot write in them any more. To delete those too:

```bash
hcommunicator account disconnect +32470000000 erase
```

Nothing is deleted in Telegram. You can also sign out the device **Hero** in the Telegram app.
