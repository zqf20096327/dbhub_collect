# learn3

learn3 is a platform for people who learn a subject by themselves and with others. It joins posts, notes, a blog, groups, chat and questions with the text that people learn from. The first subject is mathematics, with the content of [Math 3.0](https://math3.tamnd.com).

Everything that a person writes can point to a concept, a theorem or an exercise. The page of a theorem then shows your notes on it, the questions of others about it, and the articles that explain it.

**State:** early work. The [milestones](https://github.com/tamnd/learn3/issues?q=label%3Amilestone) show what is done and what comes next.

## Design

- One Go module. Each feature is a package that you can import by itself. There is no `internal/` folder.
- One binary with all features and one data folder.
- SQLite is the default database. Postgres is an option.
- Pages are HTML from the server. There is no Node and no front end build.
- Each feature can export and erase the data of a person.

[docs/architecture.md](docs/architecture.md) has the packages and the rules between them.

## Run

Take the file for your system from the [releases](https://github.com/tamnd/learn3/releases), or build it with Go 1.27:

```sh
go install github.com/tamnd/learn3/cmd/learn3@latest
learn3 init --owner kim --insecure
learn3 serve
```

Then open http://127.0.0.1:4330. People can make an account by invite, write posts, reply, quote and react, follow, mute and block each other, make lists of people, and find posts by tag. They can report a post or a person, and the moderators have a queue. [docs/run.md](docs/run.md) shows how to run it as a service or in a container, and has the settings, the backups and how to check that a file is from us.

With a pack of content, people read the books, work on the exercises, keep cards of what they want to remember, and follow a path to a goal. [docs/study.md](docs/study.md) has the rules for what learn3 says about your study.

A person who does not understand something asks a question at that place in the book, and other people answer it with a hint or a solution. Articles, shared notes and the prompts at the end of a chapter have comments. A reader reports an error in a book, and an editor sees what is still open. A learner gives a proof to other people, and they write remarks on its steps. [docs/discussion.md](docs/discussion.md) has the rules.

One box finds all of this: the books, your notes, the posts, the articles and the questions. You can leave out accents, and you can write a formula. [docs/search.md](docs/search.md) says why one result is above another.

The page of notifications tells you who answered you, checked your proof or follows you, and what is new about a tag or a concept that you follow. A letter each morning has what you did not see. [docs/notifications.md](docs/notifications.md) has the rules.

People who study together make a group: a circle of friends, a class or a community. They let others in with an invite, on request, or without a question. A channel of a group has a chat, questions and longer discussions, a shelf with the notes and articles that the members share, news from the people who run the group, or a plan with steps, days and meetings. [docs/groups.md](docs/groups.md) has the roles, the channels and the limits.

Two or more people can also write to each other outside of a group. A first message from a person whom you do not know waits until you accept it. [docs/messages.md](docs/messages.md) says who can write to you and who can read the messages.

For one person on one computer, `learn3 serve --single` is enough. It has the library, the notes and your study, with no account and no settings file.

## Use as a library

```go
app, err := learn3.New(learn3.Config{DB: d}, yourFeature)
```

[full/full.go](full/full.go) shows how the binary joins its features. The app is an `http.Handler`, so it fits into a server that you already have. [examples/questions](examples/questions) is a feature with a table, two routes, an event, export and erase, in about 120 lines.

## Test

```sh
go test ./...
```

## Licence

The code has the MIT licence. Content packs have their own licences. The text of Math 3.0 is under CC BY-NC-SA 4.0.
