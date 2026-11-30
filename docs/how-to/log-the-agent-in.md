# Log the agent in inside the container

`ankor task` and `ankor new --describe` need Claude Code to be logged in inside the project's container. The login is kept in the project's `agent-auth` Docker volume, so you do it once per project. Your own `~/.claude` is never used.

1. Inside the project, run:

   ```sh
   ankor agent login
   ```

   Claude Code shows a link and a code. Open the link, sign in and paste the code back.

2. Check it:

   ```sh
   ankor agent status
   ```

   `✓ agent login` means the agent is ready.

## Use a token instead

If you cannot log in interactively (for example on a server), create a long-lived token with `claude setup-token` on a machine where you are logged in, and put it in the project's `.env`, which Git ignores:

```sh
CLAUDE_CODE_OAUTH_TOKEN=<your token>
```

Ankor passes `.env` to the container. Never commit the token; the gitleaks hook blocks commits that contain one.

## Log out

```sh
docker compose run --rm app claude auth logout
```

Removing the project's volumes (`docker compose down --volumes`) also removes the login.
