# ![jes_icon.28.png](docs/ru/images/jes_icon.28.png) Job Execution System

**Job Execution System (JES)** is a high-performance, scalable system for the durable execution of jobs, including complex workflows. \
JES is implemented as a Java library based on Spring Boot.

The concept of durable execution assumes that a job can be transferred to another machine at any point in time while preserving its execution state. The need for transfer arises in the event of hardware or software errors, or due to resource constraints.

## Documentation

* 🇬🇧 **[CHANGELOG](CHANGELOG.md)**
* 🇷🇺 **[Документация JES](docs/ru)**
* 🇷🇺🇨🇳🇬🇧 **[jesproject.dev](https://jesproject.dev)**

## Requirements

- Java 17+
- Spring Boot 2, 3 or 4
- PostgreSQL 15+

## Getting Started

1. Add the library to your project. \
   Maven:
   ```xml
   <dependency>
        <groupId>dev.jesproject</groupId>
        <artifactId>job-execution-system</artifactId>
        <version>2.0.1</version>
   </dependency>
   ```
   Gradle:
   ```kotlin
   implementation(group = "dev.jesproject", name = "job-execution-system", version = "2.0.1")
   ```
2. [Create and configure the database](db/readme.md)
3. Add the `@EnableJobExecutionSystem` annotation to your application's main class.
4. Start a job in your application by calling `jobSystem.startJob(bean::method, parameters)`.

    ```java
    @Service
    public class HelloService {
        private final JobSystem jobSystem;

        public void runHelloJobs() {
            //1. Start a job
            jobSystem.startJob(this::hello, "World");
        }

        public void hello(String name) {
            //2. Execute a job
            log.info("Hello, {}!", name);
        }
    }
    ```

## Example

```java
// Example of a goods delivery order workflow
@Service
public class OrderWorkflow {
    private final JobSystem jobSystem;
    private final PaymentService paymentService;
    private final DeliveryService deliveryService;

    // Start the order processing workflow
    public void start(String orderId) {
        JobOptions options = JobOptions.jobWithExternalId(orderId);
        jobSystem.startJob(options, this::processOrder, String.class, orderId);
    }

    // Get the execution status of an order
    public String getStatus(String orderId) {
        Job job = jobSystem.getJobByExternalId(orderId).orElseThrow();
        if (!job.isFinished()) return "IN PROGRESS";
        if (job.isFailed()) return "FAILED. " + job.getFailure().getMessage();
        return "SUCCESS: " + job.get(String.class);
    }

    // Execute the order
    public String processOrder(String orderId) {
        // 1. Charge the payment and get the receipt
        String receipt = jobSystem.execute(paymentService::chargePayment, String.class, orderId);

        try {
            //2. Deliver the ordered goods
            jobSystem.execute(deliveryService::deliverGoods, orderId);
        } catch (JobFailure e) {
            //3. Delivery failed, refund the payment
            jobSystem.execute(paymentService::rollbackPayment, orderId, receipt);
            throw e;
        }

        // Success! Return the receipt.
        return receipt;
    }
}
```

## Key Concepts

* **Job** - a public method of a Spring bean executed by JES.
* **Job hierarchy** - a job can start other jobs, becoming their parent; a job without a parent is a root job, and started jobs are child jobs.
* **Determinism & idempotency** - child jobs are treated as deterministic: the same job with the same parameters is executed only once and returns the cached result on next attempt to start it.
* **Signals** - arbitrary messages sent to a job (`jobSystem.signal`) and handled by the job; a job can be canceled with `jobSystem.cancel`.
* **State & context** - saved state keeps variables between reruns; `Job.determine` makes non-deterministic operations deterministic.
* **Retry policy** - errors are retried (infinitely by default); a `JobFailure` stops retries; an interrupt is not an error.

## Key Advantages

* Workflow orchestration with an unlimited nesting level (job hierarchy) with support for parallel and sequential execution.
* At Least Once job execution guarantee (or At Most Once when needed).
* Automatic job state recovery after faults, up to the complete loss of all application instances.
* Support for even job distribution among application instances.
* Typed context passing between jobs with polymorphism support.
* Trace information passing (trace_id, span_id, etc.) down the job hierarchy.
* Jobs can be stopped (canceled) by an external signal and, if necessary, interrupted.
* Ability to pass arbitrary signals between jobs.
* Persistence of arbitrary context across restarts of a single job.
* Ability to publish the execution progress of long-running jobs.
* A lightweight test environment is available for testing and writing unit tests for jobs without requiring a database.
* Job execution duration is unlimited.
* High performance. 7000 jobs per second on a c2r4 DB, 30K on c8r16.
* Low latency. Only 1-2 ms from job submission to execution (depends on network latency to the database).
* Job history search based on arbitrary attributes.
* Automatic metrics collection and publication.
* HTTP API for viewing and managing jobs.

## Typical Use Cases

* Idempotent job execution.
* At least once code execution.
* Scheduled / delayed execution.
* MapReduce-style processing.
* Distributed multithreading.
* Transactional Outbox.
* Distributed retry.
* Saga.

## Reliability

JES reliability is ensured by the following features:
* Infinite retries on errors by default.
* On error, a job is retried from its last checkpoint.
* A single job is executed at one point in time on only one application instance.
* Heartbeats for running jobs allow detecting faults and recovering quickly.
* Automatic recovery of health when connectivity is lost or the database goes down.
* JES monitors database availability and the state of application instances and publishes it via metrics and a HealthIndicator.
* The number of database connections is strictly limited (using HikariCP), and JES itself minimizes the number of database connections.
* Both the total number of concurrently running jobs and the number per job type or resource are limited as needed.
* Idempotency of creating root and child jobs.

## License

* **[Apache License v2.0](LICENSE)**