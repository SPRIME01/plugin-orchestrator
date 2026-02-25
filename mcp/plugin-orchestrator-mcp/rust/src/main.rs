fn main() {
    let args: Vec<String> = std::env::args().collect();
    if args.iter().any(|a| a == "--healthcheck") {
        println!("ok");
        std::process::exit(0);
    }
    println!("plugin-orchestrator-mcp stub");
}
