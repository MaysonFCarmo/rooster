
import requests

from engine.connectors.wordpress import WordPressConnector


def main():

    print("=" * 60)
    print("ROOSTER | DISCOVERY ENGINE")
    print("A new dawn for legacy websites.")
    print("=" * 60)

    connector = WordPressConnector()

    print("\nConsultando WordPress...")

    try:
        posts = connector.get_posts()

        print(f"\nTotal de publicações: {len(posts)}")

        for post in posts:

            print("-" * 60)
            print(f"ID: {post.source_id}")
            print(f"Tipo: {post.source_type}")
            print(f"Título: {post.title}")
            print(f"Slug: {post.slug}")
            print(f"Status: {post.status}")
            print(f"URL: {post.source_url}")
            print(
                f"Tamanho HTML: "
                f"{len(post.content_html)} caracteres"
            )

        print("\nDescoberta concluída com sucesso.")

    except (requests.RequestException, ValueError, KeyError) as error:

        print(f"\nErro durante a descoberta: {error}")
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
