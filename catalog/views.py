from django.http import HttpResponse

def index(request):
    html = """
    <html>
        <head>
            <meta charset="UTF-8">
            <title>個人資料</title>
        </head>
        <body style="font-family: Microsoft JhengHei; background-color: #f8f9fa; text-align: center; padding-top: 100px;">
            <h1>個人資料</h1>
            <p>學校：<strong>台北商業大學</strong></p>
            <p>學號：<strong>11256014</strong></p>
            <p>姓名：<strong>顏彤羽</strong></p>
        </body>
    </html>
    """
    return HttpResponse(html)
