const assert=require('assert'); const vscode=require('vscode');
exports.run=async()=>{const ext=vscode.extensions.getExtension('ahmed-alsarem.flutter-turbo'); assert.ok(ext); await ext.activate(); const registered=await vscode.commands.getCommands(true); for(const command of ext.packageJSON.contributes.commands) assert.ok(registered.includes(command.command),command.command);};
