"""
FAQ dataset for the chatbot.

Replace the contents of FAQS below with your own topic/product's
questions and answers. Each entry needs:
  - "question": the canonical way a user might ask something
  - "answer": the response to give

You can add multiple phrasings for the same answer as separate entries
(e.g. "How do I reset my password?" and "I forgot my password" both
pointing to the same answer) — this improves matching accuracy since
the model learns more ways users phrase the same intent.
"""

FAQS = [
    {
        "question": "What is CloudDrive?",
        "answer": "CloudDrive is a cloud storage service that lets you upload, "
                   "store, and share files securely from any device."
    },
    {
        "question": "How do I create an account?",
        "answer": "Click 'Sign Up' on the homepage, enter your email and a "
                   "password, then verify your email address to activate your account."
    },
    {
        "question": "I forgot my password, how do I reset it?",
        "answer": "Go to the login page and click 'Forgot Password'. Enter your "
                   "email and we'll send you a link to reset it."
    },
    {
        "question": "How much storage do I get for free?",
        "answer": "Free accounts include 15GB of storage. Paid plans start at "
                   "100GB and go up to 2TB."
    },
    {
        "question": "How do I upgrade my storage plan?",
        "answer": "Go to Settings > Billing, choose a plan, and enter your "
                   "payment details to upgrade instantly."
    },
    {
        "question": "Can I share files with other people?",
        "answer": "Yes, right-click any file or folder and select 'Share' to "
                   "generate a link or invite people by email."
    },
    {
        "question": "How do I cancel my subscription?",
        "answer": "Go to Settings > Billing > Cancel Subscription. You'll keep "
                   "access until the end of your current billing period."
    },
    {
        "question": "Is my data encrypted?",
        "answer": "Yes, all files are encrypted both in transit and at rest "
                   "using industry-standard AES-256 encryption."
    },
    {
        "question": "What happens if I delete a file by mistake?",
        "answer": "Deleted files go to the Trash folder and stay there for 30 "
                   "days before being permanently removed, so you can restore them anytime."
    },
    {
        "question": "Can I access my files offline?",
        "answer": "Yes, you can mark files or folders for offline access in the "
                   "mobile or desktop app, and they'll sync automatically when you're back online."
    },
    {
        "question": "Which devices are supported?",
        "answer": "CloudDrive works on Windows, macOS, Linux, iOS, and Android, "
                   "plus any web browser."
    },
    {
        "question": "How do I contact customer support?",
        "answer": "You can reach support via the Help Center chat, or email "
                   "support@example.com. We typically respond within 24 hours."
    },
    {
        "question": "Is there a file size limit for uploads?",
        "answer": "Free accounts can upload files up to 5GB each. Paid plans "
                   "raise this limit to 50GB per file."
    },
    {
        "question": "Can I recover a permanently deleted file?",
        "answer": "Once a file is permanently deleted from the Trash, it cannot "
                   "be recovered, so please double-check before emptying the Trash."
    },
    {
        "question": "Do you offer a mobile app?",
        "answer": "Yes, CloudDrive has free apps for iOS and Android available "
                   "on the App Store and Google Play."
    },
]
