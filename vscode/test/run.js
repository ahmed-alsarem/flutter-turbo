const path=require('path'); const {runTests}=require('@vscode/test-electron');
runTests({extensionDevelopmentPath:path.resolve(__dirname,'..'),extensionTestsPath:path.join(__dirname,'suite.js'),launchArgs:['--disable-workspace-trust']}).catch(e=>{console.error(e);process.exitCode=1;});
