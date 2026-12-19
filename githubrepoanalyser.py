import requests
import json

def save_report(username, total_repos, total_stars, languages, top_repos):

    report_data={"username":username, "total_repos":total_repos, "total_stars": total_stars, "languages":  languages, "top_repos": top_repos }


    filename=f"{username}_report.json"

    with open(filename,"w", encoding="utf-8") as f:
        json.dump(report_data, f, indent=4)
        print(f"Report saved to {filename}")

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


        top=[]  # top repos list will be stored in this array

        print(f"\n-----Github Summary for @{username} ---")
        print(f"Total Public Repos: {len(repos)}")
        print(f"Total stars: {total_stars}")
        print(f"Languages used: {languages}")
        print("\nTop 3 Repos:")
        for r in top_repos:
            top.append(f" -{r['name']} ({r['stargazers_count']} stars) | {r.get('language', 'N/A')}")

        print(top)

        save_report(username, len(repos), total_stars, languages, top)


    except requests.exceptions.RequestException as e:
        print("Network error:",e)


if __name__ == "__main__":
    user = input("Enter a Github username (eg., torvalds, tiangolo): ").strip()
    analyse_github_user(user)
