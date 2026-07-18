from django.shortcuts import render

main

posts = {
    "data": [ {"id": 1, "title": "Python", "author": "maksym", "date": "17.07.2026", "views": 250},
            {"id": 2, "title": "Django", "author": "maksym", "date": "15.07.2026", "views": 90},
            {"id": 3, "title": "PostgreSQL", "author": "maksym", "date": "10.07.2026", "views": 180}
    ]
}

posts["data"] = sorted(posts["data"], key=lambda x: x["id"], reverse=True)

def index(request):
    return render(request, "posts/index.html", context=posts)