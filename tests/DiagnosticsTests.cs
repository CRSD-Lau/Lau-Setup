// Author, Creator, Last Modified By: Neil Mitchell
using System;
using System.IO;
using System.Net;
using LauSetup;

public static class DiagnosticsTests {
    static void Check(bool ok,string reason) { if(!ok)throw new Exception(reason); }
    sealed class SyntheticException:Exception { public SyntheticException(string message,int code,Exception inner):base(message,inner){HResult=code;} }
    public static void Run() {
        var catalog=new Catalog{InstallerVersion="fixture",Version="fixture"};
        var inner=new WebException("secret-token https://private.example/path",WebExceptionStatus.Timeout);
        inner.Data["secret"]="do-not-copy";
        var outer=new IOException(@"Cannot read C:\Users\Private\OneDrive\private-fixture-file.dat",inner);
        var facts=new DiagnosticFailure(outer,DiagnosticStage.PrepareClient);
        string report=SetupDiagnostics.Build(catalog,null,false,false,false,outer.Message,facts);
        Check(report.Contains("Failure stage: prepare-client"),"Preparation stage missing");
        Check(report.Contains("Exception category: io")&&report.Contains("HResult: 0x80131620"),"Outer category or HRESULT lost");
        Check(report.Contains("WebException status: Timeout"),"Nested network status lost");
        foreach(string privateValue in new[]{"secret-token","private.example","do-not-copy","C:\\Users","Private","private-fixture-file.dat"})Check(!report.Contains(privateValue),"Private diagnostic value escaped");
        Check(report.Contains("[redacted path]"),"Existing redaction changed");
        var unknown=new DiagnosticFailure(new SyntheticException("secret",unchecked((int)0x81234567),null),(DiagnosticStage)999);
        Check(unknown.Stage=="other"&&unknown.Category=="other"&&unknown.HResult=="0x81234567"&&unknown.WebStatus=="not-applicable","Unknown classification failed");
        Check(new DiagnosticFailure(new WebException("secret",(WebExceptionStatus)999),DiagnosticStage.Install).WebStatus=="unknown","Undefined network status exposed");
        Check(new DiagnosticFailure(new UnauthorizedAccessException("private"),DiagnosticStage.Restore).Category=="access-denied","Access category missing");
        Check(new DiagnosticFailure(new ArgumentException("private"),DiagnosticStage.PlanInstall).Stage=="plan-install","Plan stage missing");
        Check(new DiagnosticFailure(null,DiagnosticStage.Other).HResult=="unavailable","Null failure not handled");
        string legacy=SetupDiagnostics.Build(catalog,null,false,false,false,"Cannot read /home/private/game/file");
        Check(!legacy.Contains("/home/private")&&!legacy.Contains("Failure stage:"),"Legacy diagnostics changed");
        Console.WriteLine("PASS privacy-safe diagnostic stage, category, HRESULT, nested network status and redaction");
    }
}
