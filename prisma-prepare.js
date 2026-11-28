const { execSync } = require("child_process");

console.log("--> Running Prisma preparation script...");

try {
  console.log("Generating Prisma client...");
  execSync("npx prisma generate", { stdio: "inherit" });
} catch (err) {
  console.error("Warning: Prisma generate failed:", err.message);
}

if (process.env.DATABASE_URL) {
  console.log("--> DATABASE_URL detected. Synchronizing schema to database...");
  try {
    execSync("npx prisma db push --accept-data-loss", { stdio: "inherit" });
    console.log("--> Database schema synchronized successfully!");
  } catch (err) {
    console.error("--> Warning: prisma db push encountered an issue:", err.message);
  }
} else {
  console.log("--> No DATABASE_URL found in environment. Skipping prisma db push.");
}
