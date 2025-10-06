from pyscript import document

def submit_message(e):
    """triggers after send message is pressed
    displays thank you with message"""
    
    # gets user inputs and message
    name = document.getElementById("cname").value or "Anonymous"
    email = document.getElementById("cemail").value or "No email provided"
    msg = document.getElementById("cmsg").value or "No message"

    # structure of response
    response_text = (
        f"Thank you, {name}!\n"
        f"We received your message:\n\"{msg}\"\n\n"
        f"We will reply soon, check your email: {email}"
    )

    # displays the response on the webpage
    document.getElementById("response").innerText = response_text
