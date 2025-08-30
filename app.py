from flask import Flask,render_template,request
import requests

app=Flask(__name__)


API_KEY="6b3a827300cd80871cbf065f1a55d170"

@app.route("/", methods=["GET","POST"])
def index():
    bg_color = "default"
    my_data=None
    if request.method=="POST":
        City=request.form.get('city')
        url=f"https://api.openweathermap.org/data/2.5/weather?q={City}&appid={API_KEY}&units=metric"
        response = requests.get(url)
        data = response.json()

        my_data ={
        "city": data["name"],
        "temperature": data['main']['temp'],
        "humidity": data['main']['humidity'],
        "weather": data['weather'][0]['description'],
        }
    return render_template("index.html",my_data=my_data)


if __name__=="__main__":
    app.run(debug=True)

