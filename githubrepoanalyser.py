import requests

def analyse_github_user(username):

    base= "https://"+ "api" + ".github.com"
    url= f"{base}/users/{username}/repos"

    #url=f"https://github.com{username}/repos"

    try:
        response=requests.get(url, timeout=30)

        if response.status_code == 404:

            print(f"User '{username}' not found.")
            return

        if response.status_code !=200:
            print(f"API error: {response.status_code}")
            return

        repos=response.json()

        if not repos:
            print("No public repositories found.")
            return

        total_stars=0
        languages={}

        for repo in repos:
            total_stars+=repo.get("stargazers_count",0)

            lang= repo.get("language")

            if lang:
                languages[lang] = languages.get(lang,0)+1

        top_repos= sorted(repos, key=lambda r: r.get("stargazers_count",0), reverse=True)[:3]


        print(f"\n-----Github Summary for @{username} ---")
        print(f"Total Public Repos: {len(repos)}")
        print(f"Total stars: {total_stars}")
        print(f"Languages used: {languages}")
        print("\nTop 3 Repos:")
        for r in top_repos:
            print(f" -{r['name']} ({r['stargazers_count']} stars) | {r.get('language', 'N/A')}")

    except requests.exceptions.RequestException as e:
        print("Network error:",e)


if __name__ == "__main__":
    user = input("Enter a Github username (eg., torvalds, tiangolo): ").strip()
    analyse_github_user(user)
