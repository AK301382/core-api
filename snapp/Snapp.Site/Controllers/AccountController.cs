using Microsoft.AspNetCore.Authentication;
using Microsoft.AspNetCore.Authentication.Cookies;
using Microsoft.AspNetCore.Mvc;
using Microsoft.Extensions.Configuration;
using Microsoft.IdentityModel.Tokens;
using Snapp.Core.Interfaces;
using Snapp.Core.ViewModels;
using Snapp.DataAccessLayer.Entites;
using System.IdentityModel.Tokens.Jwt;
using System.Security.Claims;

namespace Snapp.Site.Controllers
{
    public class AccountController : Controller
    {
        private IAccount _account;

        public AccountController(IAccount account)
        {
            _account = account;
        }

        public IActionResult Register()
        {
            return View();
        }

        [HttpPost]
        public async Task<IActionResult> Register(RegisterViewModel viewModel)
        {
            if (ModelState.IsValid)
            {
                User user = await _account.RegisterUser(viewModel);

                if (user != null)
                {
                    return RedirectToAction(nameof(Active));
                }                
            }

            return View(viewModel);
        }

        public IActionResult Driver()
        {
            return View();
        }

        [HttpPost]
        public async Task<IActionResult> Driver(RegisterViewModel viewModel)
        {
            if (ModelState.IsValid)
            {
                User user = await _account.RegisterDriver(viewModel);

                if (user != null)
                {
                    return RedirectToAction(nameof(Active));
                }
            }

            return View(viewModel);
        }



        public IActionResult Active()
        {
            ViewBag.IsError = false;

            return View();
        }

        [HttpPost]
        public async Task<IActionResult> Active(ActiveViewModel viewModel)
        {
            if (ModelState.IsValid)
            {
                User user = await _account.ActiveUser(viewModel);

                if (user != null)
                {
                    ViewBag.IsError = false;

                    var claims = new List<Claim>()
                    {
                        new Claim(ClaimTypes.NameIdentifier, user.Id.ToString()),
                        new Claim(ClaimTypes.Name, user.Username)
                    };

                    var identity = new ClaimsIdentity(claims, CookieAuthenticationDefaults.AuthenticationScheme);
                    var principal = new ClaimsPrincipal(identity);

                    var properties = new AuthenticationProperties()
                    {
                        IsPersistent = true
                    };

                    await HttpContext.SignInAsync(principal, properties);

                    return RedirectToAction("Index", "DriverPanel");
                }
            }

            ViewBag.IsError = true;

            return View(viewModel);
        }

    }
}
