# CI | Tidbits | Artifact Reuse

Harness University tidbit: make files in one stage, and use the same files in the next stage, without building them again.

## At a glance

```
Build stage                              Release stage
a machine with your code                 a new machine, without your code

movie-night.pyz    -- share -->          Artifacts   -- get -->   run the app
scan-report.txt    -- share -->          (Harness)   -- get -->   read the report
```

An **artifact** is a file that your build makes, like an app, a test report, or a scan report.

Every stage starts on its own machine with an empty folder, and that folder is gone when the stage ends. So a file from one stage isn't there in the next one, unless you share it. Here, two commands do that:

```
harness push pipeline_artifact movie-night.pyz scan-report.txt     # in the Build stage
harness pull pipeline_artifact movie-night.pyz                     # in the Release stage
```

Harness keeps the files with the run, so you don't need a storage account. You can also open or download them from the **Artifacts** tab.

## What's in this repo

```
.
├── .harness/artifact-reuse.yaml   The pipeline, with both stages
└── movie_night/                   A tiny app that adds up the cost of a movie night
    ├── __main__.py
    └── prices.py
```

The app only uses what comes with Python.

## Before you start

Fork this repo first, so you have your own version to change. Then you need:

- A Harness account and a project with the CI module.
- A GitHub connector. [Connect Harness to GitHub](#connect-harness-to-github) shows how to make one.
- Somewhere to run the build. The steps below use Harness Cloud, but you have other options:

| Where it runs | What you need |
| --- | --- |
| **Harness Cloud** (used here) | Harness Cloud build credits. No delegate |
| **Your own Kubernetes cluster** | A delegate in the cluster |
| **Your own computer or VMs** | A delegate and a Harness runner |

A **delegate** is a small program that connects Harness to your own machines. [Run it without Harness Cloud](#run-it-without-harness-cloud) says where to install it, and what to change.

Artifacts is a beta feature. It's already turned on, so there's nothing to enable.

### Connect Harness to GitHub

A **connector** is a saved login that lets Harness read your repo. If you don't have one yet:

1. In your project, go to **Project Settings**, then **Connectors**, and select **New Connector**, then **GitHub**.
2. For the URL type, choose **Account** and enter `https://github.com`.
3. Add your GitHub username and a personal access token. Harness saves the token as a secret.
4. Choose to connect through the **Harness Platform**, because Harness Cloud needs that.

The Harness docs have [every option](https://developer.harness.io/harness-platform/use-harness-platform/connectors/code-repositories/add-a-github-connector).

In the pipeline, `connectorRef` is the connector's ID. What goes in `repoName` depends on the URL you gave the connector:

| Connector's URL | `repoName` |
| --- | --- |
| `https://github.com` | `YOUR_NAME/ci-tidbits-artifact-reuse` |
| `https://github.com/YOUR_NAME` | `ci-tidbits-artifact-reuse` |
| The repo's own URL | Leave the line out |

## Step 1: Create the pipeline

1. In your project, go to **Pipelines** and select **Create a Pipeline**.
2. Name it `Artifact Reuse` and select **Start**.
3. Switch to **YAML**, select **Edit YAML**, and then **Enable**. Replace everything in the editor with `.harness/artifact-reuse.yaml`.
4. Set `orgIdentifier`, `projectIdentifier`, `connectorRef`, and `repoName` to your own.
5. Select **Save**.

### How it works

**The Build stage** has your code, and makes both files:

1. **Build App** packs the `movie_night` folder into one file, `movie-night.pyz`, and prints its fingerprint. A fingerprint (SHA-256) is a long code worked out from what's in a file. If the file changes, so does the code.
2. **Scan Code** checks the code for security problems with [Bandit](https://bandit.readthedocs.io/), and writes `scan-report.txt`.
3. **Share Files** installs the Harness CLI, a small command-line tool, and sends both files to Harness.

**The Release stage** has `cloneCodebase: false`, so it doesn't copy your code:

1. **Look First** counts the files in the folder.
2. **Get Files** gets both files, and prints the app's fingerprint again.
3. **Read Report** prints the scan report.
4. **Run App** runs the app.

Both stages install the CLI, because each one runs on its own machine. The commands need no login: inside a pipeline, Harness gives them what they need.

## Step 2: Run it

Select **Run**, choose the `main` branch, and select **Run Pipeline**.

In the Build stage, **Build App** prints a fingerprint. Yours will be different, but it looks like this:

```
93c27e72c136db9061b7eec6c42e4e15df1df2e8e133076316cda4d1bb06202c  movie-night.pyz
```

In the Release stage, **Look First** shows an empty folder:

```
Files in this stage: 0
```

After **Get Files**, both files are there, and the fingerprint is the same as in the Build stage. So it's the same file, and nobody built it again. **Read Report** and **Run App** then use them:

```
No issues identified.
```

```
Movie night for 4 friends
Total price: 62.00
```

## Step 3: Find the files

Open the **Artifacts** tab on the run. Both files are there:

- Select `scan-report.txt` to read it in your browser.
- Select **Download** next to `movie-night.pyz` to save it. If you have Python on your computer, `python3 movie-night.pyz` runs it.

Harness keeps the files for 30 days, unless you change that in **Default Settings**, under **Continuous Integration**, with **Native Artifact Retention (Days)**.

## Make it your own

- **Share a whole folder.** `harness push pipeline_artifact reports` sends the folder and everything in it. You get files back one at a time, with their path, like `harness pull pipeline_artifact reports/index.html`.
- **Keep files from different steps apart.** Add `--destination`, like `--destination linux`. A file with the same name in the same place replaces the older one.
- **Share something other than Python.** Any file works, up to 5 GiB each.

### Share files with another pipeline

These two commands only work inside one run. To use a file in another pipeline, publish it in a place that both pipelines can reach:

- [Harness Artifact Registry](https://developer.harness.io/artifact-registry/use-artifact-registry/platform-integrations/ci-ar-integrations), with the **Upload Artifacts to Harness Artifact Registry** step
- [Amazon S3](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-s3), [Google Cloud Storage](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-gcs-step-settings), or [JFrog](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-jfrog)

### Is this the same as caching?

No. A cache saves time on things that you could download again, like packages. If it's missing, the build is only slower. An artifact is what your build made, and the next stage can't work without it.

## Run it without Harness Cloud

The demo was run on Harness Cloud. For anything else, install a delegate first, and then change the parts below in **both** stages.

### Install a delegate

1. In your project, go to **Project Settings**, then **Delegates**, and select **New Delegate**.
2. Choose **Kubernetes** for a cluster, or **Docker** for your own computer or VMs.
3. Give it a name, copy the commands that Harness shows, and run them on your side.

The Harness docs have [every step and option](https://developer.harness.io/harness-platform/use-harness-platform/delegates/delegate/install-delegates/overview).

### On your own Kubernetes cluster

1. With the delegate in your cluster, add a [Kubernetes cluster connector](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/set-up-a-kubernetes-cluster-build-infrastructure) that uses it.
2. In both stages, replace `platform` and `runtime` with your cluster:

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

3. Steps run in containers here, so give all seven steps an image that has Python and `curl`, under the step's `spec`. The Docker connector tells Harness where to get the image. Docker Hub works without a login: in **New Connector**, choose **Docker Registry**, enter `https://index.docker.io/v2/`, and pick **Anonymous**.

```yaml
connectorRef: YOUR_DOCKER_CONNECTOR
image: python:3.12
```

### On your own computer or VMs

Set up a [local runner](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/define-a-docker-build-infrastructure) or [your own VMs](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/vm-build-infrastructure) first, and pick **Local** or **VMs** on each stage's **Infrastructure** tab. Then add the same image to all seven steps as above, so the machine itself doesn't need Python.

## Clean up

Delete the pipeline when you're done. That also deletes the files it shared, so download anything you want to keep first. On Harness Cloud, the machines go away by themselves after every build.

## If something goes wrong

| What you see | What to do |
| --- | --- |
| The build stops while it clones the code | Check `repoName` against your connector's URL, in the table above |
| `failed to access file: stat movie-night.pyz: no such file or directory`, in **Share Files** | The file isn't there. Check the name, and that the step that makes it ran in the same stage |
| `server returned 404 Not Found for "movie-night.pyz"`, in **Get Files** | Nothing was shared under that name in this run. Copy the name from the **Artifacts** tab |
| `harness: command not found` | Keep the `curl` line in the step. Every stage needs its own copy of the CLI |

## Learn more

- [Artifacts in Harness CI](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/artifacts)
- [Share data across steps and stages](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/caching-ci-data/share-ci-data-across-steps-and-stages)
- [Harness CLI commands in CI](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/harness-cli-migration)
