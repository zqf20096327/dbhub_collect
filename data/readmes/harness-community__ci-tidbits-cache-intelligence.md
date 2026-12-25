# CI | Tidbits | Cache Intelligence

Harness University tidbit: make your second build skip the downloads, with two lines of YAML.

## At a glance

```
Clone code  -->  Restore cache  -->  Build and Test  -->  Save cache
                 added by Harness    your step            added by Harness
                       ^                                        |
                       +----------- used by the next run -------+
```

You write one step. Harness adds the restore step before it and the save step after it.

| | First run | Next runs |
| --- | --- | --- |
| Restore cache | Finds nothing | Brings back your dependencies |
| Build and Test | Downloads hundreds of files | Downloads nothing new |
| Save cache | Stores `.m2/repository` | Refreshes it |

## Why you need it

Most build systems today start every build on a fresh machine, and throw it away afterwards. So Maven downloads the same libraries again on every build, even when nothing has changed.

**Cache Intelligence** keeps those files between builds. It finds `pom.xml`, knows that Maven keeps its libraries in `.m2/repository`, and saves that folder for the next run.

## What's in this repo

```
.
├── .harness/cache-intelligence.yaml   The pipeline
├── pom.xml                            Dependencies. The cache key comes from this file
└── src/                               A small Spring Boot app with one test
```

## Before you start

Fork this repo first, so you have your own version to change. Then you need:

- A Harness account and a project with the CI module.
- A GitHub connector in that project. [Step 1](#step-1-connect-harness-to-github) shows how to make one.
- Somewhere to run the build. The steps below use Harness Cloud, but you have other options:

| Where it runs | What you need | How it caches |
| --- | --- | --- |
| **Harness Cloud** (used here) | Harness Cloud build credits. No delegate, no storage bucket | Cache Intelligence |
| **Your own Kubernetes cluster** | A delegate in the cluster, and a storage bucket | Cache Intelligence |
| **Your own computer or VMs** | A delegate, a Harness runner, and a storage bucket | Restore Cache and Save Cache steps |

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
| `https://github.com` | `YOUR_NAME/ci-tidbits-cache-intelligence` |
| `https://github.com/YOUR_NAME` | `ci-tidbits-cache-intelligence` |
| The repo's own URL | Leave the line out |

The Harness docs have [every option for GitHub connectors](https://developer.harness.io/harness-platform/use-harness-platform/connectors/code-repositories/add-a-github-connector).

## Step 2: Create the pipeline

1. In your project, go to **Pipelines** and select **Create a Pipeline**.
2. Name it `Maven Cache Intelligence` and select **Start**.
3. Switch to **YAML**, select **Edit YAML**, and then **Enable**. Replace everything with [.harness/cache-intelligence.yaml](.harness/cache-intelligence.yaml).
4. Change `orgIdentifier`, `projectIdentifier`, `connectorRef`, and `repoName` to your own.
5. Select **Save**.

The two lines that matter are in the stage:

```yaml
caching:
  enabled: true
```

In the visual editor, it's the **Enable Cache Intelligence** switch on the stage's **Overview** tab. Harness often turns it on for new build stages, so you may already have it in other pipelines.

## Step 3: Run it once

Select **Run**, choose the `main` branch, and run the pipeline.

- **Restore Cache From Harness** shows `file not found`. That's expected, because nothing is saved yet. The step shows as failed, Harness ignores it, and the build carries on.
- **Build and Test** prints a long list of `Downloading from central`.
- **Save Cache to Harness** ends with `cache save complete`.

## Step 4: Run it again

Don't change anything. Run the pipeline on `main` once more.

- **Restore Cache From Harness** ends with `all directories successfully restored`.
- **Build and Test** has no downloads, and finishes much faster.

## Run it without Harness Cloud

The demo was run on Harness Cloud. For anything else, install a delegate first, and then change the parts below.

### Install a delegate

1. In your project, go to **Project Settings**, then **Delegates**, and select **New Delegate**.
2. Choose **Kubernetes** for a cluster, or **Docker** for your own computer or VMs.
3. Give it a name, copy the commands that Harness shows, and run them on your side.

The Harness docs have [every step and option](https://developer.harness.io/harness-platform/use-harness-platform/delegates/delegate/install-delegates/overview).

### On your own Kubernetes cluster

1. With the delegate in your cluster, add a [Kubernetes cluster connector](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/set-up-a-kubernetes-cluster-build-infrastructure) that uses it.
2. Tell Harness where to keep the cache. In your account's [default settings](https://developer.harness.io/harness-platform/use-harness-platform/settings/default-settings#continuous-integration), under **Continuous Integration**, add your bucket: Amazon S3, Google Cloud Storage, Azure Blob Storage, or anything S3-compatible.
3. In the pipeline, replace `platform` and `runtime` with your cluster:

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

4. Steps run in containers here, so give the **Build and Test** step an image that has Maven and Java 17, under the step's `spec`. Remove the `export JAVA_HOME` line. The Docker connector tells Harness where to get the image. Docker Hub works without a login: in **New Connector**, choose **Docker Registry**, enter `https://index.docker.io/v2/`, and pick **Anonymous**.

```yaml
connectorRef: YOUR_DOCKER_CONNECTOR
image: maven:3.9-eclipse-temurin-17
```

Keep the two `caching` lines as they are.

### On your own computer or VMs

Set up a [local runner](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/define-a-docker-build-infrastructure) or [your own VMs](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/vm-build-infrastructure) first, and pick **Local** or **VMs** on the stage's **Infrastructure** tab.

Here, use the **Restore Cache** and **Save Cache** steps with your own bucket. Take out the two `caching` lines, and give the build step the same image as above. Share Maven's folder between the steps, in the stage's `spec`:

```yaml
sharedPaths:
  - /root/.m2
```

Then add one step before **Build and Test**, and one after it:

```yaml
- step:
    type: RestoreCacheS3
    name: Restore Cache From S3
    identifier: Restore_Cache_From_S3
    spec:
      connectorRef: YOUR_AWS_CONNECTOR
      region: us-east-1
      bucket: YOUR_BUCKET
      key: maven-{{ checksum "pom.xml" }}
      archiveFormat: Tar
```

```yaml
- step:
    type: SaveCacheS3
    name: Save Cache to S3
    identifier: Save_Cache_to_S3
    spec:
      connectorRef: YOUR_AWS_CONNECTOR
      region: us-east-1
      bucket: YOUR_BUCKET
      key: maven-{{ checksum "pom.xml" }}
      sourcePaths:
        - /root/.m2
      archiveFormat: Tar
```

Using Google Cloud Storage? There are [the same two steps for GCS](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/save-cache-in-gcs).

## Good to know

- **The key:** it's a hash of `pom.xml`. Change a dependency, and the next run starts a new cache.
- **How long it's kept:** 15 days on Harness Cloud, and every save resets the clock. In your own bucket, you decide.
- **Other tools:** Gradle, Yarn, Go, Bazel, and .NET work the same way. For anything else, set `key` and `paths` yourself. `paths` without a `key` turns caching off.
- **Docker images:** this caches your libraries. For image layers, use [Docker Layer Caching](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/docker-layer-caching).

## Clean up

Delete the pipeline when you're done. On Harness Cloud, you don't have to delete the cache. It goes away after 15 days without a new save. If you used your own bucket, delete it there.

## If something goes wrong

| What you see | What to do |
| --- | --- |
| The build stops while it clones the code | Check `repoName` against your connector's URL, in Step 1 |
| `release version 17 not supported` | The Harness Cloud machine starts on Java 11. Keep the `export JAVA_HOME` line in the step |
| The first run already brings back a cache | All the pipelines in your account share their caches, and somebody built the same `pom.xml` before. Add a comment to `pom.xml`, and you get a new key |
| Every run says `file not found` | Check that the build passed. A failed build doesn't save the cache |
| No restore step at all | Check that `caching` sits under the stage's `spec`, not under a step |

## Learn more

- [Cache Intelligence](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/cache-intelligence)
- [Which build infrastructure is right for you](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/which-build-infrastructure-is-right-for-me)
- [Harness Cloud](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/use-harness-cloud-build-infrastructure)
