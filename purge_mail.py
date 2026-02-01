import imaplib
import datetime

# --- CONFIGURATION ---
EMAIL = "youremail@gmail.com"
PASSWORD = "your-password"  
IMAP_SERVER = "imap.gmail.com"

# Update this list with the top offenders from your audit!
TARGET_DOMAINS = [
    "academia-mail.com", "aerostartyperatings.com", "aiprm.com", "alibaba.com", 
    "aliexpress.com", "ambitionbox.com", "astromary.com", "binance.com", 
    "boc.lk", "booking.com", "brandcrowd.com", "canva.com", "certmike.com", 
    "clickbank.com", "codewithmosh.com", "coursera.org", "daraz.lk", "depositphotos.com", 
    "dhgate.com", "dialog.lk", "dreamstime.com", "edx.org", "educba.com", 
    "facebookmail.com", "fathersonsclothing.com", "freshersindia.in", "flutterflow.io",
    "gasper.co", "geeksforgeeks.org", "getpocket.com", "github.com", "gmail.com", 
    "google.com", "googleusercontent.com", "grammarly.com", "hundiesnotifications.com",
    "instagram.com", "iu.org", "kittl.com", "leanmurali.com", "linkedin.com", 
    "lyceum.lk", "medium.com", "microsoft.com", "mintpay.lk", "mobbin.com", 
    "myfonts.com", "myprotein.com", "mytruwood.com", "nationstrust.com", 
    "oreilly.com", "pantech.ai", "paykoko.com", "pickme.lk", "prolific.com", 
    "quora.com", "satoshihero.com", "scholarship-positions.com", "scottmax.com", 
    "scribd.com", "sellthetrend.com", "shein.com", "shopify.com", "skill.getujobs.com",
    "spotify.com", "stackoverflow.email", "starterstory.com", "strikingly.com", 
    "studentbeans.com", "temu.com", "temuemail.com", "thepandamanofficial.com", 
    "tripadvisor.com", "ttdeye.com", "turing.com", "uber.com", "udemy.com", 
    "udemymail.com", "warriorsway.in", "xmglobal.com", "yiume.com", 
    "youngla.com", "youtube.com", "zendrop.com"
]

def fast_purge():
    try:
        print(f"[{datetime.datetime.now()}] Initializing High-Speed Connection...")
        mail = imaplib.IMAP4_SSL(IMAP_SERVER)
        mail.login(EMAIL, PASSWORD)
        mail.select("inbox")

        total_purged = 0

        for domain in TARGET_DOMAINS:
            query = f'FROM "{domain}"'
            print(f"🔍 Scanning for: {domain}...")
            status, messages = mail.search(None, query)
            
            if status == "OK" and messages[0]:
                email_ids = messages[0].split()
                count = len(email_ids)
                print(f"🔥 Found {count} emails. Starting bulk move...")

                # Optimization: Process in batches of 500 to prevent server timeouts
                batch_size = 500
                for i in range(0, count, batch_size):
                    batch = email_ids[i : i + batch_size]
                    # Convert list of IDs to a comma-separated string
                    ids_str = b",".join(batch).decode()
                    
                    # SINGLE command to move the entire batch to Trash
                    mail.store(ids_str, '+X-GM-LABELS', '\\Trash')
                    print(f"   ✅ Moved {min(i + batch_size, count)} / {count}...")

                total_purged += count
            else:
                print(f"✅ {domain} is already clear.")

        if total_purged > 0:
            print(f"\n[{datetime.datetime.now()}] Finalizing changes (Expunging)...")
            mail.expunge()
            print(f"✨ SUCCESS! Total emails cleared: {total_purged}")
        
        mail.logout()

    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    fast_purge()