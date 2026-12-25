# CI | Tidbits | Connector Scope

Harness University tidbit: use three connectors in one pipeline, each from a different level: account, organization, and project.

## At a glance

A **connector** is a saved connection from Harness to another tool, like GitHub or Docker Hub. Harness has three levels, and you can make a connector at any of them:

```
Account                 your whole company in Harness
└── Organization        a group of projects, like one department
    └── Project         where your pipelines are
```

The level decides who can use the connector, and how you write it in a pipeline:

| Level | Who can use it | In the pipeline | In this repo |
| --- | --- | --- | --- |
| **Account** | Every project in the account | `account.CONNECTOR_ID` | Docker Hub |
| **Organization** | Every project in that organization | `org.CONNECTOR_ID` | Google's public registry |
| **Project** | Only that project | `CONNECTOR_ID` | GitHub |

If you leave out `account.` or `org.`, Harness only looks in your project.

## What's in this repo

```
.
├── .harness/connector-scope.yaml   The pipeline, with a connector from each level
├── backend/                        Python: adds up a coffee order
│   ├── order.py
│   └── test_order.py
└── frontend/                       JavaScript: shows the price on the page
    ├── price.js
    └── price.test.js
```

The tests only use what comes with Python and Node.js.

## Before you start

Fork this repo first, so you have your own version to change. Then you need:

- A Harness account and a project with the CI module.
- Permission to make connectors in your account and your organization. If you don't have it, ask your Harness admin, or see [If you can only use your project](#if-you-can-only-use-your-project).
- Somewhere to run the build. The steps below use Harness Cloud, but you have other options:

| Where it runs | What you need |
| --- | --- |
| **Harness Cloud** (used here) | Harness Cloud build credits. No delegate |
| **Your own Kubernetes cluster** | A delegate in the cluster |
| **Your own computer or VMs** | A delegate and a Harness runner |

A **delegate** is a small program that connects Harness to your own machines. [Run it without Harness Cloud](#run-it-without-harness-cloud) says where to install it, and what to change.

## Step 1: Make the connectors

The form is the same at every level. Only the place where you open it changes. None of these images need a login, so there are no passwords for the first two.

### Account level: Docker Hub

1. Go to **Account Settings**, then **Connectors**, and select **New Connector**, then **Docker Registry**.
2. Name it `Tidbits Docker Hub`. Harness turns that into the ID `Tidbits_Docker_Hub`.
3. Choose **DockerHub**, enter `https://index.docker.io/v2/`, and set **Authentication** to **Anonymous**.
4. Choose **Connect through Harness Platform**, then **Save and Continue**. Wait for the test to pass, and select **Finish**.

### Organization level: Google's public registry

1. Open your organization, go to **Organization Settings**, then **Connectors**, and select **New Connector**, then **Docker Registry**.
2. Name it `Tidbits Google Registry`. The ID is `Tidbits_Google_Registry`.
3. Choose **Other (Docker V2 compliant)**, enter `https://mirror.gcr.io`, and set **Authentication** to **Anonymous**.
4. Choose **Connect through Harness Platform**, then **Save and Continue**. Wait for the test to pass, and select **Finish**.

### Project level: GitHub

You may already have this one. If you don't:

1. In your project, go to **Project Settings**, then **Connectors**, and select **New Connector**, then **GitHub**.
2. For the URL type, choose **Account** and enter `https://github.com`.
3. Add your GitHub username and a personal access token. Harness saves the token as a secret.
4. Choose to connect through the **Harness Platform**, because Harness Cloud needs that.

What goes in `repoName` depends on the URL you gave the connector:

| Connector's URL | `repoName` |
| --- | --- |
| `https://github.com` | `YOUR_NAME/ci-tidbits-connector-scope` |
| `https://github.com/YOUR_NAME` | `ci-tidbits-connector-scope` |
| The repo's own URL | Leave the line out |

The Harness docs have every option for [Docker](https://developer.harness.io/harness-platform/use-harness-platform/connectors/artifact-repositories/add-a-docker-registry-connector) and [GitHub](https://developer.harness.io/harness-platform/use-harness-platform/connectors/code-repositories/add-a-github-connector) connectors.

## Step 2: Create the pipeline

1. In your project, go to **Pipelines** and select **Create a Pipeline**.
2. Name it `Connector Scope` and select **Start**.
3. Switch to **YAML**, select **Edit YAML**, and then **Enable**. Replace everything in the editor with `.harness/connector-scope.yaml`.
4. Set `orgIdentifier`, `projectIdentifier`, the GitHub `connectorRef`, and `repoName` to your own.
5. Select **Save**.

### How it works

- **Get the code.** `connectorRef: Github_Public` has no prefix, so Harness looks in the project.
- **Test Backend** runs in a Python image. `account.Tidbits_Docker_Hub` tells Harness to use the connector from the account.
- **Test Frontend** runs in a Node.js image. `org.Tidbits_Google_Registry` tells Harness to use the connector from the organization.

In the visual editor you don't type the prefix. Open a step, expand **Optional Configuration**, and select the **Container Registry** field. There's a tab for each level: **Project**, **Organization**, and **Account**. Pick a connector, and Harness writes the prefix for you.

## Step 3: Run it

Select **Run**, choose the `main` branch, and select **Run Pipeline**. The log of each step shows where its image came from.

**Test Backend**, with the account's connector:

```
Status: Downloaded newer image for python:3.13-alpine
```

```
Ran 3 tests
OK
```

**Test Frontend**, with the organization's connector:

```
Status: Downloaded newer image for mirror.gcr.io/library/node:24-alpine
```

```
pass 2
fail 0
```

## Step 4: Leave out a prefix

This one is easy to forget, so try it once. In the pipeline's YAML, change `org.Tidbits_Google_Registry` to `Tidbits_Google_Registry`, save, and run it again. Harness lets you save it, but the run fails:

```
Connector not found for identifier : [Tidbits_Google_Registry] with scope: [PROJECT]
```

The connector is still there. Harness looked for it in the project, because there's no prefix. Put `org.` back, and the run passes.

## Which level should I use?

- Start in the **project**. Harness recommends this too, because it keeps things separate.
- Move it to the **organization** when several projects in the same organization need it.
- Use the **account** for what the whole company shares.

Two more things to know when a connector has a password or token:

- The connector can only use secrets from its own level or a higher one. An account connector needs an account secret, not one from a project.
- People need access to the connector where it was made. A role in the project isn't enough for a connector in the account or organization. [Access control](https://developer.harness.io/harness-platform/use-harness-platform/platform-access-control) explains how to give it.

### If you can only use your project

Make both Docker connectors in **Project Settings**, and leave out `account.` and `org.` in the pipeline. The build works the same way, but no other project can use them.

## Run it without Harness Cloud

The demo was run on Harness Cloud. For anything else, install a delegate first, and then change the stage.

### Install a delegate

1. In your project, go to **Project Settings**, then **Delegates**, and select **New Delegate**.
2. Choose **Kubernetes** for a cluster, or **Docker** for your own computer or VMs.
3. Give it a name, copy the commands that Harness shows, and run them on your side.

The Harness docs have [every step and option](https://developer.harness.io/harness-platform/use-harness-platform/delegates/delegate/install-delegates/overview).

### On your own Kubernetes cluster

1. With the delegate in your cluster, add a [Kubernetes cluster connector](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/set-up-a-kubernetes-cluster-build-infrastructure) that uses it. It can be at any level too.
2. In the stage, replace `platform` and `runtime` with your cluster:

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

The steps already have an image, so they stay the same. The lines about the images are in the **Initialize** log here, not in each step.

### On your own computer or VMs

Set up a [local runner](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/define-a-docker-build-infrastructure) or [your own VMs](https://developer.harness.io/continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/vm-build-infrastructure) first, and pick **Local** or **VMs** on the stage's **Infrastructure** tab. The steps stay the same.

## Clean up

Delete the pipeline first. Then delete `Tidbits Docker Hub` in **Account Settings** and `Tidbits Google Registry` in **Organization Settings**, under **Connectors**, so nobody else starts using them. On Harness Cloud, the machine goes away by itself after every build.

## If something goes wrong

| What you see | What to do |
| --- | --- |
| `Connector not found ... with scope: [PROJECT]` | The prefix is missing. Add `account.` or `org.` |
| `Connector not found ... with scope: [ACCOUNT]` or `[ORG]` | The ID is wrong, or the connector is at another level. Copy the ID from the **Connectors** page |
| The build stops while it clones the code | Check `repoName` against your connector's URL, in Step 1 |
| `toomanyrequests` while it gets an image | The registry limits downloads without a login. Wait and run it again, or add a login to the connector |

## Learn more

- [Connectors in Harness](https://developer.harness.io/harness-platform/use-harness-platform/connectors/connectors-overview)
- [Organizations and projects](https://developer.harness.io/harness-platform/use-harness-platform/organizations-and-projects)
- [Access control and levels](https://developer.harness.io/harness-platform/use-harness-platform/platform-access-control)
