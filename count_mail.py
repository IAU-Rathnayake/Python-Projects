import imaplib
from collections import Counter
import datetime

# --- CONFIGURATION ---
EMAIL = "youremail@gmail.com"
PASSWORD = "your-password"  
IMAP_SERVER = "imap.gmail.com"

def analyze_inbox_balanced():
    try:
        print(f"[{datetime.datetime.now()}] Connecting to server...")
        mail = imaplib.IMAP4_SSL(IMAP_SERVER)
        mail.login(EMAIL, PASSWORD)
        mail.select("inbox")

        # Get all mail IDs
        status, data = mail.search(None, "ALL")
        mail_ids = data[0].split()
        total_mails = len(mail_ids)
        print(f"📥 Total emails detected: {total_mails}")

        senders = []
        chunk_size = 500  

        print(f"🚀 Starting bulk fetch in chunks of {chunk_size}...")

        for i in range(0, total_mails, chunk_size):
            batch = mail_ids[i : i + chunk_size]
            ids_str = b",".join(batch).decode()
            
            # Fetch only the 'From' header for the batch
            _, msg_data = mail.fetch(ids_str, '(BODY[HEADER.FIELDS (FROM)])')
            
            for response_part in msg_data:
                if isinstance(response_part, tuple):
                    header_content = response_part[1].decode('utf-8', errors='ignore')
                    if "From:" in header_content:
                        # Extract domain logic
                        parts = header_content.split('@')
                        if len(parts) > 1:
                            domain = parts[-1].split('>')[0].split()[0].lower()
                            senders.append(domain)

            print(f"   ✅ Progress: {min(i + chunk_size, total_mails)} / {total_mails} processed")

        # Analyze Results
        stats = Counter(senders)
        results = stats.most_common(25)

        # Output to Console
        print("\n" + "="*45)
        print(f"{'DOMAIN':<30} | {'COUNT':<10}")
        print("-" * 45)
        for domain, count in results:
            print(f"{domain:<30} | {count:<10}")
        print("="*45)

        # Save to File
        with open("inbox_audit_results.csv", "w") as f:
            f.write(f"Inbox Audit,{datetime.datetime.now()}\n")
            for domain, count in results:
                f.write(f"{domain},{count}\n")
        
        print(f"\n📁 Results also saved to 'inbox_audit_results.csv'")
        mail.logout()

    except Exception as e:
        print(f"❌ Error occurred: {e}")

if __name__ == "__main__":
    analyze_inbox_balanced()