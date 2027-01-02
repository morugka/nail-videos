import { Config } from "@remotion/cli/config";
import { existsSync } from "node:fs";

Config.setVideoImageFormat("jpeg");
Config.setOverwriteOutput(true);

// In Claude cloud sessions Remotion can't download its own browser, so use the pre-installed one
const shell = "/opt/pw-browsers/chromium_headless_shell";
if (existsSync(shell)) {
  Config.setBrowserExecutable(shell);
}
