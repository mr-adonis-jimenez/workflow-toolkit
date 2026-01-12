async function runWorkflow(steps = []) {
  for (const step of steps) {
    console.log(`Running step: ${step.name}`);
    await step();
  }
}

const steps = [
  async () => console.log("Validate input"),
  async () => console.log("Call API"),
  async () => console.log("Persist results"),
];

runWorkflow(steps).catch(console.error);
