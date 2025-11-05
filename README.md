Resend is a fast and reliable email API service designed to help developers send transactional emails with ease. By integrating Resend into your project, you can programmatically send, track, and manage emails without worrying about complex SMTP configurations.

### Getting Started

1. **Install the Resend Python SDK**  
   If you haven't already, add the Resend package:

   ```
   uv add resend
   ```

2. **Obtain your Resend API Key**  
   - Go to [https://resend.com/api-keys](https://resend.com/api-keys) to generate an API key.
   - **Never share your API key publicly.**

3. **Set up your API key as an environment variable:**

   ```
   export RESEND_API_KEY=your_api_key_here
   ```

4. **Sample Usage**

   Here’s a Python example to send an HTML email:

   ```python
   import os
   import resend

   resend.api_key = os.environ["RESEND_API_KEY"]

   params: resend.Emails.SendParams = {
       "from": "Your Name <onboarding@resend.dev>",
       "to": ["recipient@example.com"],
       "subject": "Hello from Resend",
       "html": "<strong>This is a test email sent using Resend!</strong>",
   }

   email = resend.Emails.send(params)
   print(email)
   ```

### Documentation

- See the [Resend Python SDK Docs](https://resend.com/docs/send-with-python) for more options and advanced use.
- [Official Resend Documentation](https://resend.com/docs)

### Why Use Resend?

- **Speed**: Fast email delivery
- **Reliability**: High deliverability rates
- **Developer Experience**: Simple API, robust SDKs

---
