# Hello, microservice

A step-by-step exercise to see how a microservice actually works before you design one.

You will build a service with **one job**: someone sends it a name, it records a greeting, and anyone
can read the greetings back. You build it one piece at a time, and you check each piece works before
you add the next.

```
you ──HTTP──▶ API Gateway ──▶ Lambda ──▶ DynamoDB
              (the contract)  (the job)  (its own data)
```

**Time:** about 40 minutes, plus the extensions if you finish early.
**Where:** the AWS Learner Lab.

**How to use this sheet:** do every numbered step, in order, exactly as written. After most steps
there is a ✅ **You should see** line. If what you see doesn't match, stop and fix it before you go
on, or put your hand up. The 💭 questions are for thinking about what you just saw. Jot down an
answer, because you'll use them in Step 6.

---

## Step 0 · Get into AWS (~3 min)

1. Open the Learner Lab and click **Start Lab**.
2. Wait until the dot next to **AWS** turns **green**.
3. Click **AWS**. The AWS console opens in a new tab.
4. Look at the top-right of the console, next to your account name. It must say **N. Virginia**. If
   it doesn't, click it and choose **US East (N. Virginia) us-east-1**.

✅ **You should see:** the AWS console home page, with **N. Virginia** in the top-right.

---

## Step 1 · A function that says hello (~7 min)

1. In the search bar at the top of the console, type **Lambda** and click **Lambda**.
2. Click **Create function**.
3. Leave **Author from scratch** selected.
4. **Function name:** type `hello-svc`
5. **Runtime:** choose **Python 3.12**.
6. Click **Change default execution role** to expand it.
7. Select **Use an existing role**.
8. **Existing role:** choose **LabRole**.
9. Click **Create function** at the bottom right.

✅ **You should see:** a green banner saying the function was created, and a code editor containing
`lambda_function.py`.

10. In the code editor, select everything in `lambda_function.py` and delete it.
11. Type (or paste) exactly this:

    ```python
   import json

   def lambda_handler(event, context):
      return {"statusCode": 200, "body": "Hello, world"}
    ```

12. Click **Deploy**.

✅ **You should see:** a message saying the function was updated successfully.

13. Click **Test**.
14. If you're asked to create a test event: **Event name** `hello-test`, leave the JSON as it is, and
    click **Save**. Then click **Test** again.

✅ **You should see:** an **Execution result** with `"statusCode": 200` and `"body": "Hello, world"`.

💭 You didn't start a server. Who is running this code, and when does it run?

---

## Step 2 · Give it a front door (~5 min)

1. Scroll up to the **Function overview** box at the top of the page.
2. Click **+ Add trigger**.
3. **Select a source:** choose **API Gateway**.
4. Select **Create a new API**.
5. **API type:** select **HTTP API**.
6. **Security:** choose **Open**.
7. Click **Add**.

✅ **You should see:** the Function overview now shows **API Gateway** connected to `hello-svc`.

8. Click the **Configuration** tab, then **Triggers** in the left-hand menu.
9. Find **API endpoint**. It looks like
   `https://abc123.execute-api.us-east-1.amazonaws.com/default/hello-svc`.
10. Copy that whole URL and paste it into a notepad. You will need it again.
11. Paste the URL into a new browser tab and press Enter.

✅ **You should see:** `Hello, world` in the browser.

💭 Your browser has no idea Lambda exists. What does it actually know about this service?

---

## Step 3 · Give it its own data (~5 min)

1. Open a new browser tab with the AWS console. In the search bar, type **DynamoDB** and click
   **DynamoDB**.
2. In the left-hand menu, click **Tables**.
3. Click **Create table**.
4. **Table name:** type `hello-greetings`
5. **Partition key:** type `id` and leave the type as **String**.
6. Leave **Table settings** on **Default settings**.
7. Click **Create table** at the bottom.

✅ **You should see:** `hello-greetings` in the list with status **Creating**. Wait until it changes
to **Active**. Refresh the page if you need to.

---

## Step 4 · Connect the function to its data (~7 min)

1. Go back to the Lambda tab with `hello-svc` open.
2. Click the **Configuration** tab, then **Environment variables** in the left-hand menu.
3. Click **Edit**, then **Add environment variable**.
4. **Key:** `TABLE`  **Value:** `hello-greetings`
5. Click **Save**.

✅ **You should see:** `TABLE` = `hello-greetings` listed under Environment variables.

6. Click the **Code** tab.
7. Select everything in `lambda_function.py` and delete it.
8. Paste exactly this:

   ```python
   import json, os, uuid, datetime
   import boto3

   table = boto3.resource("dynamodb").Table(os.environ["TABLE"])

   def lambda_handler(event, context):
       if event["requestContext"]["http"]["method"] == "POST":
           name = json.loads(event.get("body") or "{}").get("name")
           if not name:
               return {"statusCode": 400,
                       "body": json.dumps({"error": "name is required"})}
           item = {"id": str(uuid.uuid4()), "name": name,
                   "at": datetime.datetime.now(datetime.timezone.utc).isoformat()}
           table.put_item(Item=item)
           return {"statusCode": 201, "body": json.dumps(item)}
       return {"statusCode": 200, "body": json.dumps(table.scan(Limit=20)["Items"])}
   ```

9. Click **Deploy**.

✅ **You should see:** a message saying the function was updated successfully.

> **Don't click Test from here on.** The console's test event doesn't look like a real web request,
> so the function will fail on it. You'll test through the API instead, in the next step.

💭 Read the code. A `POST` does one thing, and anything else does another. What is each one for?

---

## Step 5 · Use it (~10 min)

1. In the console's top bar, click the **CloudShell** icon (it looks like `>_`). A terminal opens at
   the bottom of the page. The first time, it takes a minute to start.
2. Type this, pasting **your** API endpoint from Step 2 after the `=` with no spaces, then press
   Enter:

   ```bash
   URL=https://abc123.execute-api.us-east-1.amazonaws.com/default/hello-svc
   ```

3. Record a greeting. Copy the whole line, paste it, and press Enter:

   ```bash
   curl -i -X POST "$URL" -H "Content-Type: application/json" -d '{"name":"Sam"}'
   ```

✅ **You should see:** `HTTP/2 201` near the top, and at the bottom a line containing an `id`,
`"name": "Sam"` and a timestamp.

4. Read the greetings back:

   ```bash
   curl -i "$URL"
   ```

✅ **You should see:** `HTTP/2 200`, and a list containing your greeting.

5. Send a greeting with no name:

   ```bash
   curl -i -X POST "$URL" -H "Content-Type: application/json" -d '{}'
   ```

✅ **You should see:** `HTTP/2 400` and `name is required`.

6. Go to the DynamoDB tab. In the left-hand menu, click **Explore items**, then click
   `hello-greetings`.

✅ **You should see:** a row for `Sam`, with the same `id` the first command returned.

7. Send two or three more greetings with different names, then read them back again.

💭 Three requests, three different status codes. Who decided what each one would be?

---

## Step 6 · Pull it apart (~10 min, in pairs)

Answer these together, using what you actually saw.

1. **The contract.** Write down exactly what a caller sends and what it gets back, for success and for
   each kind of failure. That is the whole interface. What else would a caller need to know?
2. **Owning its data.** Only your function touches the table. What would go wrong if a second system
   started writing to the table directly?
3. **Duplicates.** Send the exact same `POST` twice. How many rows do you get? If this were an audit
   log, is that what you'd want? What would the request need to contain so the service could tell a
   repeat from a new event?
4. **Failure.** Suppose DynamoDB was slow for a minute. What would the caller experience? What could
   you put between the function and the table so the caller isn't kept waiting?
5. **Scale.** A thousand people send a `POST` at the same moment. What do *you* have to do to handle
   that?

---

## Extensions — if you finish early

These give you less help. Each one builds on the service you already have. Do them in any order.
Test each change with `curl` the way you did in Step 5.

### Extension A · See inside the service

Every time the function runs, it writes a log.

1. In your function, open the **Monitor** tab and click **View CloudWatch logs**.
2. Open the most recent log stream. Find the `START`, `END` and `REPORT` lines for one request.
3. Add `print(json.dumps(event))` as the first line inside `lambda_handler`. **Deploy**, then send a
   request.
4. Find the printed event in the newest log stream.

💭 Find the HTTP method, the path and the body inside the event. How much of the original request
does your function actually get to see? How long did the request take, and how much was billed?

### Extension B · Fetch one greeting

Add a way to get a single greeting by its `id`:
`curl -i "$URL?id=<an id from Step 5>"`

**Hints:**

- The query string arrives in `event.get("queryStringParameters")`. It's `None` when there isn't one.
- `table.get_item(Key={"id": the_id})` returns a dict. The greeting is under `"Item"`, and that key
  is missing if nothing was found.
- What should the status code be when the `id` doesn't exist?

### Extension C · Stop the duplicates (answers Step 6, question 3)

Make the **caller** supply the `id`, so that sending the same greeting twice stores it only once.

**Hints:**

- Read `id` from the request body instead of generating it with `uuid`. Return `400` if it's missing.
- `put_item` takes a condition that makes the write fail if the row already exists:
  `ConditionExpression="attribute_not_exists(id)"`
- A failed condition raises
  `table.meta.client.exceptions.ConditionalCheckFailedException`. Catch it.
- When a duplicate arrives, should the caller get an error, or a success that says "already have it"?
  Decide, and be able to say why.

### Extension D · Put a queue in the middle (answers Step 6, question 4)

Split the service in two so the caller never waits on the database:

```
you ──▶ API Gateway ──▶ hello-svc ──▶ SQS queue ──▶ hello-writer ──▶ DynamoDB
                        (accepts)                   (stores)
```

**Hints:**

- Create a **Standard** SQS queue called `hello-queue`.
- Change `hello-svc` so a `POST` sends the greeting to the queue with
  `boto3.client("sqs").send_message(QueueUrl=..., MessageBody=json.dumps(item))` and returns `202`
  instead of writing to the table.
- Create a second function, `hello-writer` (Python 3.12, **LabRole**). Add a trigger with **SQS** as
  the source and choose `hello-queue`.
- `hello-writer` receives `event["Records"]`. Each record's `"body"` is one greeting to `put_item`.

💭 The `POST` now returns `202`, not `201`. What exactly is the service promising the caller now? What
happens to a greeting if `hello-writer` is broken for ten minutes?

---

## Clean up

Delete everything you built. Leaving it running uses your lab budget.

1. **API Gateway** → **APIs** → select `hello-svc-API` → **Delete**
2. **Lambda** → **Functions** → select `hello-svc` (and `hello-writer`, if you made it) →
   **Actions** → **Delete**
3. **DynamoDB** → **Tables** → select `hello-greetings` → **Delete**
4. **SQS** → select `hello-queue`, if you made it → **Delete**

For each delete, follow the confirmation prompt (usually typing `confirm` or the resource's name).
