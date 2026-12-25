# CI | Tidbits | Build Intelligence

Harness University tidbit: build an app with four modules, then change one, and let Build Intelligence skip the modules that didn't change.

## At a glance

A **module** is a part of your app that is built and tested on its own. **Build Intelligence** keeps what your build tool makes for each module. If nothing changed in a module, the next build brings the result back instead of making it again.

You turn it on with two lines in the build stage:

```yaml
buildIntelligence:
  enabled: true
```

The app is a small trip planner. Three modules work on their own, and the fourth one uses all of them:

```
flights ──┐
hotels  ──┼──► trip
cars    ──┘
```

You'll run the same pipeline three times:

| Run | Branch | What changed | What Gradle does |
| --- | --- | --- | --- |
| **1** | `main` | Everything is new | Builds and tests all four modules |
| **2** | `main` | Nothing | Brings all four back |
| **3** | `new-hotel-price` | One price in `hotels` | Builds `hotels` and `trip`, brings back `flights` and `cars` |

`trip` is built again in run 3 because it uses `hotels`.

## What's in this repo

```
.
├── .harness/build-intelligence.yaml   The pipeline
├── build.gradle                       The setup that every module shares
├── settings.gradle                    The list of modules
├── flights/  hotels/  cars/           Each one works out a price, and has a test
└── trip/                              Adds the three prices together
```

Every test waits 10 seconds on purpose, so this small app feels like a bigger one.

## Before you start

Fork this repo first, so you have your own version to change. On GitHub's **Create a new fork** page, clear **Copy the `main` branch only**, because run 3 uses a second branch. Then you need:

- A Harness account and a project with the CI module.
- A GitHub connector in that project. [Step 1](#step-1-connect-harness-to-github) shows how to make one.
- Somewhere to run the build. The steps below use Harness Cloud, but you have another option:

| Where it runs | What you need |
| --- | --- |
| **Harness Cloud** (used here) | Harness Cloud build credits. No delegate, and Harness keeps the saved results for you |
| **Your own Kubernetes cluster** | A delegate in the cluster, and your own storage bucket |

Build Intelligence works on Linux, in these two places. It doesn't work on a local runner or on your own VMs yet. The Harness docs list [where each CI feature works](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/which-build-infrastructure-is-right-for-me).

A **delegate** is a small program that connects Harness to your own machines. [Run it without Harness Cloud](#run-it-without-harness-cloud) says where to install it, and what to change.

## Step 1: Connect Harness to GitHub

A **connector** is a saved connection from Harness to another tool. If you already have one for GitHub, use it. If you don't:

1. In your project, go to **Project Settings**, then **Connectors**, and select **New Connector**, then **GitHub**.
2. For the URL type, choose **Account** and enter `https://github.com`.
3. Add your GitHub username and a personal access token. Harness saves the token as a secret.
4. Choose to connect through the **Harness Platform**, because Harness Cloud needs that.

What goes in `repoName` depends on the URL you gave the connector:

| Connector's URL | `repoName` |
| --- | --- |
| `https://github.com` | `YOUR_NAME/ci-tidbits-build-intelligence` |
| `https://github.com/YOUR_NAME` | `ci-tidbits-build-intelligence` |
| The repo's own URL | Leave the line out |

The Harness docs have [every option for GitHub connectors](https://developer.harness.io/harness-platform/use-harness-platform/connectors/code-repositories/add-a-github-connector).

## Step 2: Create the pipeline

1. In your project, go to **Pipelines** and select **Create a Pipeline**.
2. Name it `Build Intelligence` and select **Start**.
3. Switch to **YAML**, select **Edit YAML**, and then **Enable**. Replace everything with [.harness/build-intelligence.yaml](.harness/build-intelligence.yaml).
4. Change `orgIdentifier`, `projectIdentifier`, `connectorRef`, and `repoName` to your own.
5. Select **Save**.

To see the setting in the visual editor, open the **Build** stage and its **Overview** tab. It's the **Enable Build Intelligence** switch. Harness turns it on by default for new CI stages, so you may already have it in other pipelines.

## Step 3: Run it three times

1. **Fill it.** Select **Run**, choose the `main` branch, and run the pipeline.
2. **Change nothing.** When it's done, run it again on `main`.
3. **Change one module.** Run it a third time, and choose the `new-hotel-price` branch. If you didn't copy that branch, change `PRICE_PER_NIGHT` in `hotels/src/main/java/trip/hotels/Hotels.java` in your fork instead, change the price in its test to match, and run it on `main`.

## What you should see

Open the **Build and Test** step and go to the end of the log:

| Run | Last line from Gradle | Time in our test |
| --- | --- | --- |
| **1** | `16 actionable tasks: 16 executed` | 53 seconds |
| **2** | `16 actionable tasks: 4 executed, 12 from cache` | 8 seconds |
| **3** | `16 actionable tasks: 10 executed, 6 from cache` | 31 seconds |

Your times will be a little different. A **task** is one small job in Gradle, like compiling the code of one module or running its tests.

- `FROM-CACHE` next to a task means that Gradle didn't do it again. It got the saved result.
- The 4 tasks that still run in run 2 only pack files into a `.jar`. That takes almost no time, so Gradle doesn't save them.
- On the page of runs 2 and 3, Harness can also show **Saved ... with Harness Intelligence**. If you don't see it, ask Harness Support to turn on `CI_PARSE_SAVINGS` for your account.

## How it works

You don't change your build command. Before each step, Harness looks for a build tool in your code. For Gradle, it adds a small `init.gradle` file on the build machine, which tells Gradle where to save its results and where to look for them.

Gradle decides what can be reused. It looks at everything that goes into a task: the code, the libraries, and the Java version. If one of them changes, it does the task again.

### Other build tools

| Build tool | What you need |
| --- | --- |
| **Gradle** | Add `--profile` if you want to see the saved time in Harness |
| **Maven** | Version 3.9 or later |
| **Bazel** | Nothing extra |
| **Go** | Version 1.24 or later, and a `go.mod` file |

It works in **Run** and **Test** steps. It doesn't work for code that is compiled inside a Dockerfile, so compile it in a **Run** step first, and copy the result into the image.

### Build Intelligence or Cache Intelligence?

They save different things, and you can use both.

- **Cache Intelligence** keeps the libraries you download, so you don't download them again.
- **Build Intelligence** keeps what your own build makes, so you don't make it again.

## Run it without Harness Cloud

The demo was run on Harness Cloud. To use your own Kubernetes cluster, you need a delegate and a place to keep the saved results.

1. **Install a delegate.** In your project, go to **Project Settings**, then **Delegates**, and select **New Delegate**. Choose **Kubernetes**, give it a name, copy the commands that Harness shows, and run them on your cluster. The Harness docs have [every step and option](https://developer.harness.io/harness-platform/use-harness-platform/delegates/delegate/install-delegates/overview).
2. **Add your storage.** Go to **Account Settings**, then **Default Settings**, then **Continuous Integration**, and add your bucket. It can be on AWS S3, Google Cloud Storage, Azure Blob Storage, or any storage that works like S3. The Harness docs explain [each setting](https://developer.harness.io/harness-platform/use-harness-platform/settings/default-settings#continuous-integration).
3. **Add your cluster.** Make a [Kubernetes cluster connector](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/set-up-a-kubernetes-cluster-build-infrastructure) that uses the delegate. In the stage, replace `platform` and `runtime` with your cluster:

```yaml
infrastructure:
  type: KubernetesDirect
  spec:
    connectorRef: YOUR_CLUSTER_CONNECTOR
    namespace: YOUR_NAMESPACE
    automountServiceAccountToken: true
    nodeSelector: {}
    os: Linux
```

4. **Give the step an image.** Steps run in containers here, so add a Docker connector and an image that has Gradle to the step's `spec`:

```yaml
connectorRef: YOUR_DOCKER_CONNECTOR
image: gradle:8-jdk17
```

## Clean up

Delete the pipeline when you're done. On Harness Cloud, the machine goes away by itself after every build, and saved results that nobody updates are removed after 15 days. In your own bucket, you decide how long they stay.

## If something goes wrong

| What you see | What to do |
| --- | --- |
| Run 2 says `16 executed` again | Check that `buildIntelligence` is on, and that both runs use the same Java version |
| `Build Intelligence injection skipped: no supported build tool detected` | Harness found no build file in the folder where the step runs. Check that the repo was cloned, and that `build.gradle` is at the top of it |
| Run 1 already says `from cache` | Someone in your account built the same code before. Change a price, and run it again |
| The build stops while it clones the code | Check `repoName` against your connector's URL, in Step 1 |

## Learn more

- [Build Intelligence](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-intelligence)
- [All the CI Intelligence features, compared](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/harness-ci-intelligence)
- [How Gradle's build cache works](https://docs.gradle.org/current/userguide/build_cache.html)
