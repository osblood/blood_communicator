# Connect and Disconnect

## Once: a Client at Google

Google wants to know which program asks. So your Hero needs its own **OAuth client**. One is enough for all your Gmail accounts.

1. Open the [Google Cloud console](https://console.cloud.google.com/) and make a project.
2. Switch on the **Gmail API** in it.
3. Fill in the consent screen. Add your own Gmail address as a **test user**.
4. Make an OAuth client of the kind **Desktop app**, and download its JSON file.
5. Keep that file as a secret of your Hero:

```bash
lab secrets set GOOGLE_CLIENT_SECRET_JSON < client_secret.json
```

Then delete the file that you downloaded.

> As long as the project is in **testing**, Google ends the right after 7 days. Then you connect again. To stay connected, the project must be published. Google may then want to check it first.

## Connect an Account

```bash
hcommunicator account gmail
```

1. The command shows a page of Google. Open it in your browser, choose your account, and say yes.
2. The browser then goes to an address that begins with `http://localhost`. It finds nothing there. That is right.
3. Copy the whole address from the address bar, and paste it in the terminal. You have 15 minutes for this.

The first mails come in now. That can take some minutes.

Do you only want to read? Then use this. Your Hero then asks Google only for the right to read. It can change nothing and send nothing:

```bash
hcommunicator account gmail read
```

## See How It Goes

```bash
hcommunicator account list
```

It shows each account, and what is wrong with it. `must be connected again` means that Google does not take the key any more. Connect again with the same command. Nothing comes in twice.

## Disconnect

```bash
hcommunicator account disconnect you@gmail.com
```

Your Hero gives the right back to Google and deletes its key. The mails that were pulled in stay on your Hero. To delete those too:

```bash
hcommunicator account disconnect you@gmail.com erase
```

Nothing is deleted in Gmail. When Google cannot be reached, the command says so. Then take the right away in your Google account, under **Security**.
