from django.shortcuts import render


def home(request):
    context = {
        "company_name": "AgentCorp",
        "version": "0.1.0",
    }

    return render(request, "core/home.html", context)