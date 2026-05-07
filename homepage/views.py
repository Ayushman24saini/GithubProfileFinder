import os
import requests
from dotenv import load_dotenv
from django.shortcuts import render, redirect
import certifi

load_dotenv()

GITHUB_TOKEN = os.getenv('GITHUB_TOKEN')

def handler(username):
    if not os.getenv("TOKEN"):
        print("....... ERORRR TOKEN")
    headers = {
        'Authorization': f'Bearer {GITHUB_TOKEN}',
        'Accept': 'application/vnd.github+json',
        'X-GitHub-Api-Version': '2022-11-28',
    }

    error = None
    github_user = None
    repos = []

    try:
        user_resp  = requests.get(
            f'https://api.github.com/users/{username}',
            headers=headers,
            verify=certifi.where()
        )
        repos_resp = requests.get(
            f'https://api.github.com/users/{username}/repos?sort=stars&per_page=6',
            headers=headers,
            verify=certifi.where()
        )

        print(user_resp)

        if user_resp.status_code == 401:
            error = "Invalid GitHub token. Check your settings."
        elif user_resp.status_code == 403:
            error = "GitHub API rate limit exceeded."
        elif user_resp.status_code == 404:
            error = "User not found."
        elif user_resp.status_code != 200:
            error = f"GitHub API error. Status: {user_resp.status_code}"
        else:
            github_user = user_resp.json()
            repos       = repos_resp.json()

    except Exception as e:
        print("Something is Wrong...", e)
        error = str(e)

    return {
        'github_user': github_user,
        'repos':       repos,
        'error':       error,
        'username':    username,
    }


def homeView(request):
    if request.method == "POST":
        username = request.POST.get('user', '').strip()

        if username:
            return redirect(f'/result/?user={username}')

    return render(request, 'homepage.html')


def resultView(request):
    username = request.GET.get('user', '').strip()

    if not username:
        return redirect('/')

    resp = handler(username)
    return render(request, 'results.html', {
        'github_user': resp['github_user'],
        'repos':       resp['repos'],
        'error':       resp['error'],
        'username':    resp['username'],
    })