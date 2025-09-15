# legal_content.py

# Preloaded legal data
legal_data = {
    "Traffic Laws": {
        "What is the helmet rule?": "All two-wheeler riders must wear helmets. Fine: Rs. 100-500.",
        "Drunk driving consequences": "Penalty: Fine + imprisonment up to 6 months depending on severity.",
        "Seatbelt rules": "All car drivers and passengers must wear seatbelts. Fine: Rs. 100-500."
    },
    "Consumer Rights": {
        "How to file a complaint?": "Visit consumer forum online or write a complaint to the seller.",
        "Right to refund": "You can demand replacement or refund for defective products within 30 days.",
        "Defective product": "Seller must repair, replace, or refund the defective product."
    },
    "Cybercrime & IT Laws": {
        "Phishing attack": "Do not click suspicious links. Report at cybercrime.gov.in and preserve evidence.",
        "Social media abuse": "Report to police and use official online reporting portals.",
        "Data privacy": "Never share passwords or sensitive info. Use strong security measures."
    },
    "Women Safety & Rights": {
        "Harassment at workplace": "File complaint with Internal Complaints Committee (ICC) or police.",
        "Emergency helpline": "Dial 1091 (India) for immediate help.",
        "Legal protection": "Women are protected under IPC sections 354, 509, and POSH Act."
    }
}

# Suggested questions for UI
suggested_questions = {
    "Traffic Laws": list(legal_data["Traffic Laws"].keys()),
    "Consumer Rights": list(legal_data["Consumer Rights"].keys()),
    "Cybercrime & IT Laws": list(legal_data["Cybercrime & IT Laws"].keys()),
    "Women Safety & Rights": list(legal_data["Women Safety & Rights"].keys()),
}
